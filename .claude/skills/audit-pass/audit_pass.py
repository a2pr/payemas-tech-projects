#!/usr/bin/env python3
"""AI pass of projects/payema-tech/audit-checklist.md for one site (used by the audit-pass skill).

Usage: audit_pass.py <url>      prints compact JSON: {check_id: [result, value]}
       audit_pass.py --selftest
Results: PASS / FAIL / NOTE / N/A / CHECK (couldn't decide: goes to the manual check-in).
PageSpeed needs PSI_KEY or PAGE_SPEED_INSIGHT_API_KEY (env or repo-root .env); without it (or on error) it falls back to local Lighthouse.
"""
import datetime, html.parser, json, os, re, socket, ssl, subprocess, sys, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (PayemaTech audit)"}
TIMEOUT = 20


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True, method="GET"):
    """Return (status, headers, body_text, final_url); status 0 on network error."""
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    try:
        r = opener.open(urllib.request.Request(url, headers=UA, method=method), timeout=TIMEOUT)
        return r.status, r.headers, r.read(2_000_000).decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, "", url
    except Exception:
        return 0, {}, "", url


# --- pass/fail rules (kept pure so --selftest covers them) ---
def rule_perf(score, lcp):
    if score < 70 or lcp > 4.0:
        return "FAIL"
    return "PASS" if score >= 90 else "NOTE"  # 70-89 neutral


def rule_wp(version, latest):
    """WordPress majors are x.y; 2+ majors behind fails."""
    idx = lambda v: int(v.split(".")[0]) * 10 + int(v.split(".")[1])
    behind = idx(latest) - idx(version)
    return "FAIL" if behind >= 2 else "PASS" if behind <= 0 else "NOTE"


def rule_days(days, limit):
    return "FAIL" if days <= limit else "PASS"


def rule_php(version, active):
    """version 'x.y' from X-Powered-By; active = branches php.net still patches."""
    return "PASS" if version in active else "FAIL"


SOCIAL = r"instagram\.com|facebook\.com|tiktok\.com|youtube\.com|linkedin\.com|maps\.app\.goo\.gl|goo\.gl/maps|google\.[a-z.]+/maps"


def rule_social(host, status, body):
    """One social link: dead profile → FAIL, confirmed live → PASS, can't tell (login walls) → CHECK."""
    if status in (404, 410):
        return "FAIL"
    if "instagram" in host:  # always 200; a dead profile serves the error page, a live one an og:title with (@handle)
        return "FAIL" if "PolarisErrorRoot" in body else "PASS" if re.search(r'og:title" content="[^"]*&#064;', body) else "CHECK"
    if re.search(r"facebook|tiktok", host):  # same page for live and dead profiles
        return "CHECK"
    return "PASS" if status == 200 else "CHECK"


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.h1, self.title, self.desc, self.generator, self._in_title = [], 0, "", None, "", False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
        elif tag == "h1":
            self.h1 += 1
        elif tag == "title":
            self._in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.desc = a.get("content") or ""
        elif tag == "meta" and (a.get("name") or "").lower() == "generator":
            self.generator = a.get("content") or ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


KEY_NAMES = ("PSI_KEY", "PAGE_SPEED_INSIGHT_API_KEY")


def psi_key():
    """Key from the env, else from the repo-root .env (gitignored)."""
    for n in KEY_NAMES:
        if os.environ.get(n):
            return os.environ[n]
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.env")) as f:
            for line in f:
                name, _, val = line.strip().partition("=")
                if name.removeprefix("export ").strip() in KEY_NAMES and val:
                    return val.strip().strip("\"'")
    except OSError:
        pass
    return None


def pagespeed(url):
    key = psi_key()
    if key:
        q = urllib.parse.urlencode([("url", url), ("strategy", "mobile"), ("key", key)]
                                   + [("category", c) for c in ("performance", "seo", "accessibility")])
        try:
            with urllib.request.urlopen("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + q, timeout=120) as r:
                return json.load(r)["lighthouseResult"], "pagespeed"
        except Exception:
            pass
    try:  # ponytail: local Lighthouse scores vary by machine, internal sorting only (never quoted)
        out = subprocess.run(["npx", "-y", "lighthouse", url, "--form-factor=mobile", "--output=json", "--quiet",
                              "--only-categories=performance,seo,accessibility", "--chrome-flags=--headless"],
                             capture_output=True, text=True, timeout=180).stdout
        return json.loads(out), "local"
    except Exception:
        return None, None


def audit(url):
    if not url.startswith("http"):
        url = "https://" + url
    host = urllib.parse.urlparse(url).hostname
    domain = host[4:] if host.startswith("www.") else host
    res = {}

    lh, src = pagespeed(url)
    if lh:
        a = lh["audits"]
        score = round(lh["categories"]["performance"]["score"] * 100)
        lcp = a["largest-contentful-paint"]["numericValue"] / 1000
        cls = a["cumulative-layout-shift"]["numericValue"]
        res["1"] = [rule_perf(score, lcp), f"{score}/100 ({src})"]
        res["1a"] = ["PASS" if lcp <= 2.5 else "FAIL" if lcp > 4.0 else "NOTE", f"LCP {lcp:.1f}s"]
        res["1b"] = ["PASS" if cls <= 0.1 else "FAIL" if cls > 0.25 else "NOTE", f"CLS {cls:.2f}"]
        res["1c"] = ["NOTE", f"{a['total-byte-weight']['numericValue'] / 1e6:.1f} MB"]
        res["6b"] = ["PASS" if a.get("image-alt", {}).get("score") in (1, None) else "FAIL", "image-alt"]
        if abs(score - 70) < 10:  # only near the FAIL line, where a rerun can flip the finding
            res["1"][1] += ", near the FAIL line: rerun twice, use the median"
    else:
        for k in ("1", "1a", "1b", "1c", "6b"):
            res[k] = ["CHECK", "PageSpeed and local Lighthouse both failed"]

    status, headers, body, final = fetch(url)
    if not status or status >= 400:
        res["home"] = ["CHECK", f"home page answered {status or 'no response'}"]
        return res
    p = Page()
    p.feed(body)
    visible = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", body, flags=re.S | re.I).split()
    js_app = len(visible) < 50 and "<script" in body.lower()  # content built in the browser: HTML checks can't decide

    contact = [l for l in p.links if re.match(r"(https?://(wa\.me|api\.whatsapp\.com)/|tel:)", l, re.I)]
    res["2c"] = ["PASS" if contact else "FAIL", contact[0] if contact else "no wa.me/tel: link"]

    s, h, _, _ = fetch(f"http://{host}", follow=False)
    loc = (h.get("Location") or "") if h else ""
    res["3"] = ["PASS" if s in (301, 308) and loc.startswith("https://") else "FAIL" if s == 200 else "CHECK", f"http:// → {s} {loc}"]

    try:
        with socket.create_connection((host, 443), timeout=TIMEOUT) as sock:
            with ssl.create_default_context().wrap_socket(sock, server_hostname=host) as tls:
                end = datetime.datetime.strptime(tls.getpeercert()["notAfter"], "%b %d %H:%M:%S %Y %Z")
        days = (end - datetime.datetime.utcnow()).days
        res["3a"] = [rule_days(days, 30), f"cert expires {end:%Y-%m-%d} ({days} d)"]
    except Exception as e:
        res["3a"] = ["FAIL", f"invalid certificate: {type(e).__name__}"]

    s1 = fetch(f"https://{domain}", follow=False)[0]
    s2 = fetch(f"https://www.{domain}", follow=False)[0]
    res["3b"] = ["FAIL" if s1 == 200 and s2 == 200 else "PASS", f"bare {s1}, www {s2}"]

    hk = {k.lower() for k in headers.keys()}
    sec = ["strict-transport-security", "content-security-policy", "x-frame-options",
           "x-content-type-options", "referrer-policy", "permissions-policy"]
    have = [x for x in sec if x in hk]
    res["4"] = ["PASS" if {"strict-transport-security", "x-content-type-options"} <= hk else "FAIL" if not have else "NOTE",
                f"{len(have)}/6: {', '.join(have) or 'none'}"]

    broken, malformed, social = [], [], {}
    for l in dict.fromkeys(p.links):
        if re.match(r"https?://https?:", l, re.I) or ("@" in l and not l.lower().startswith(("mailto:", "http"))):
            malformed.append(l)
            continue
        full = urllib.parse.urljoin(final, l)
        lh_ = urllib.parse.urlparse(full).hostname or ""
        if not full.startswith("http"):
            continue
        if lh_.endswith(domain):
            if len(broken) < 40:  # ponytail: caps requests per lead, raise if sites are bigger
                st = fetch(full, method="HEAD")[0] or fetch(full)[0]
                if st >= 400 or st == 0:
                    broken.append(f"{l} ({st})")
        elif re.search(SOCIAL, full, re.I) and len(social) < 8:
            st, _, sb, _ = fetch(full)
            social[full.rstrip("/")] = rule_social(lh_, st, sb)
    res["5"] = ["FAIL" if broken or malformed else "PASS", f"broken {broken[:3]}, malformed {malformed[:3]}"]
    dead = [u for u, v in social.items() if v == "FAIL"]
    unsure = [u for u, v in social.items() if v == "CHECK"]
    res["5a"] = ["N/A" if not social else "FAIL" if dead else "CHECK" if unsure else "PASS",
                 f"dead {dead[:3]}, to check {unsure[:3]}, ok {[u for u, v in social.items() if v == 'PASS'][:3]}"]

    t = " ".join(p.title.split())
    bad_title = not t or len(t) > 60 or t.lower() in ("home", "início", "inicio", "página inicial")
    res["6"] = ["FAIL" if bad_title or not p.desc else "PASS", f"title '{t}' ({len(t)}), description {'yes' if p.desc else 'missing'}"]
    res["6a"] = ["PASS" if p.h1 == 1 else "FAIL", f"{p.h1} h1"]

    wp = "wp-content" in body or "wordpress" in p.generator.lower()
    if wp:
        m = re.search(r"WordPress (\d+\.\d+)", p.generator)
        exposed = fetch(f"{final.rstrip('/')}/readme.html")[0] == 200
        xml = "accepts POST requests only" in fetch(f"https://{host}/xmlrpc.php")[2]
        try:
            with urllib.request.urlopen("https://api.wordpress.org/core/version-check/1.7/", timeout=TIMEOUT) as r:
                latest = json.load(r)["offers"][0]["version"]
        except Exception:
            latest = None
        verdict = rule_wp(m.group(1), latest) if m and latest else "CHECK"
        php = re.search(r"PHP/(\d+\.\d+)", headers.get("X-Powered-By") or "")  # most hosts hide it
        try:
            with urllib.request.urlopen("https://www.php.net/releases/active.php", timeout=TIMEOUT) as r:
                active = [b for branches in json.load(r).values() for b in branches]
        except Exception:
            active = None
        php_old = bool(php and active) and rule_php(php.group(1), active) == "FAIL"
        if exposed or xml or php_old:
            verdict = "FAIL"
        res["7"] = [verdict, f"WP {m.group(1) if m else '?'} (latest {latest}), readme {exposed}, xmlrpc {xml}, "
                             f"PHP {php.group(1) if php else 'hidden'}{' (unsupported)' if php_old else ''}"]
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://{host}/wp-json/wp/v2/posts?per_page=1", headers=UA), timeout=TIMEOUT) as r:
                posts = json.load(r)
            newest = posts[0]["date"][:10] if posts else None
            # an old post nobody can reach from the home page doesn't make the site look abandoned
            if newest and urllib.parse.urlparse(posts[0]["link"]).path.strip("/") not in body and "/blog" not in body:
                newest = None
        except Exception:
            newest = None
    else:
        res["7"] = ["N/A", "not WordPress"]
        newest = None

    text = (body + fetch(f"https://{host}/?p=1")[2]).lower() if wp else body.lower()
    default = [w for w in ("hello world!", "olá, mundo!", "em construção") if w in text]
    stale = newest and (datetime.date.today() - datetime.date.fromisoformat(newest)).days > 182
    res["8"] = ["FAIL" if default or stale else "PASS", f"default text {default}, newest post {newest or 'n/a'}"]

    if js_app:
        for k in ("2c", "5", "6", "6a", "8"):
            if res[k][0] == "FAIL":
                res[k] = ["CHECK", res[k][1] + " (JavaScript app: confirm in the browser)"]

    rdap = f"https://rdap.registro.br/domain/{domain}" if domain.endswith(".br") else f"https://rdap.org/domain/{domain}"
    try:
        with urllib.request.urlopen(urllib.request.Request(rdap, headers=UA), timeout=TIMEOUT) as r:
            ev = {e["eventAction"]: e["eventDate"] for e in json.load(r).get("events", [])}
        exp = datetime.date.fromisoformat(ev["expiration"][:10])
        days = (exp - datetime.date.today()).days
        res["11"] = [rule_days(days, 60), f"domain expires {exp} ({days} d)"]  # expiry only, never the titular
    except Exception:
        res["11"] = ["CHECK", "RDAP lookup failed"]
    res["11a"] = ["N/A", "backups not visible from outside"]
    return res


def selftest():
    assert rule_perf(95, 2.0) == "PASS"
    assert rule_perf(80, 3.0) == "NOTE"
    assert rule_perf(69, 2.0) == "FAIL"
    assert rule_perf(95, 4.5) == "FAIL"
    assert rule_wp("6.9", "6.9") == "PASS"
    assert rule_wp("6.8", "6.9") == "NOTE"
    assert rule_wp("6.8", "7.0") == "FAIL"
    assert rule_wp("5.9", "6.1") == "FAIL"
    assert rule_days(30, 30) == "FAIL" and rule_days(31, 30) == "PASS"
    assert rule_php("7.4", ["8.2", "8.3"]) == "FAIL" and rule_php("8.3", ["8.2", "8.3"]) == "PASS"
    assert rule_social("www.instagram.com", 200, "<div id=PolarisErrorRoot>") == "FAIL"
    assert rule_social("www.instagram.com", 200, 'og:title" content="X (&#064;x)') == "PASS"
    assert rule_social("www.instagram.com", 200, "<title>Instagram</title>") == "CHECK"
    assert rule_social("www.facebook.com", 200, "") == "CHECK"
    assert rule_social("maps.app.goo.gl", 404, "") == "FAIL"
    assert rule_social("www.youtube.com", 200, "") == "PASS"
    p = Page()
    p.feed('<title> Home </title><meta name="description" content="x"><h1>a</h1><a href="https://wa.me/55">w</a>')
    assert p.title.strip() == "Home" and p.desc == "x" and p.h1 == 1 and p.links == ["https://wa.me/55"]
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 2:
        print(json.dumps(audit(sys.argv[1]), ensure_ascii=False, indent=1))
    else:
        sys.exit(__doc__)
