# Site audit checklist: AI pass + manual check-in (3 findings per lead)

Draft 2026-12-30, AI — needs human review

Site audit for one small-business lead, in two passes: **AI pass first** (Claude runs every check that can be read from the HTML, headers or an API, for a batch of leads at once), then a **manual check-in** (you do the checks that need a phone, judgement, or Google/Maps/Instagram as a real visitor sees them, and you confirm the findings). Output: pass/fail per check, then 3 findings in plain Portuguese for the first message. Rank 8 (free audit tool) automates the AI pass later, so every AI check is a plain rule with a command. Based on `projects/focandonopositivo/seo-audit-2026-12-26.md` and the product 2 audit scope in `consultancy-agency.md`.

Results are **PASS**, **FAIL**, **N/A** or **CHECK** (AI couldn't decide, so it goes to the manual check-in). Write the raw value next to each one (score, seconds, count, date) so the finding can quote it.

## Pass 1: AI (about 0 min of your time)

Run `/audit-pass` at the start of the week (`.claude/skills/audit-pass/SKILL.md`). By default it takes the 4 oldest Outreach tracker rows at Stage `1. Lead` with a Website and an empty **Audit** field; name leads to override ("/audit-pass X, Y"). Per lead it writes, in Notion: the results table in the page body, 3 draft findings in **Findings**, a draft **Site state**, and **Audit** = `AI done`. It never changes **Stage**. It also marks up to 4 no-site leads as **Audit** = `Manual only`, so both show in the tracker's **Check-in** view. The checks below are implemented in `.claude/skills/audit-pass/audit_pass.py` (stdlib Python, `--selftest` covers the pass/fail rules); the table is the spec, so change both together.

Leads with no site: skip this pass. Go straight to the manual check-in.

| # | Check | How (command) | PASS rule | FAIL rule |
|---|---|---|---|---|
| 1 | **Mobile speed** | PageSpeed API: `curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<url>&strategy=mobile&category=performance&category=seo&category=accessibility&key=$PSI_KEY"` (free key, see AI rules) | Performance ≥ 90 | Performance < 70, **or** LCP > 4.0 s (70–89 is neutral) |
| 1a | Load time (LCP) | same response, `largest-contentful-paint` | ≤ 2.5 s | > 4.0 s |
| 1b | Layout shift (CLS) | same response, `cumulative-layout-shift` | ≤ 0.1 | > 0.25 |
| 1c | Page weight | same response, `total-byte-weight` | Note only: write the MB in the results for the call ("as imagens pesam X MB"). Never a finding, it repeats check 1 | — |
| 2c | Contact link present | home HTML: `wa.me`, `api.whatsapp.com` or `tel:` links | Present and well formed | None, or malformed → manual taps it |
| 3 | **HTTPS** | `curl -sI http://<domain>` | One 301/308 hop to `https://` | Loads on `http://` without redirect |
| 3a | Certificate | `echo \| openssl s_client -servername <domain> -connect <domain>:443 2>/dev/null \| openssl x509 -noout -enddate` | Valid, expires in > 30 days | Expired, wrong name, or ≤ 30 days |
| 3b | One address only | `curl -sI https://<domain>` and `https://www.<domain>` | One redirects (301) to the other | Both answer 200 (duplicate site, fnp finding 2) |
| 4 | **Security headers** | `curl -sI https://<domain>` | `Strict-Transport-Security` **and** `X-Content-Type-Options` present | None of HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy (fnp finding 1) |
| 5 | **Broken links (home page)** | Extract `href`s from the home HTML, `curl -s -o /dev/null -w '%{http_code}'` each | 0 internal 4xx/5xx, no malformed links | Any internal 4xx/5xx, or a malformed link (`http://Https://`, email without `mailto:`). Social links are check 5a |
| 5a | **Social links** | Every Instagram, Facebook, TikTok, YouTube, LinkedIn and Google Maps link on the home page, fetched | Profile loads (Instagram: page has the `(@handle)` title; others: 200) | 404/410, or Instagram's "Profile isn't available" page (dead or renamed profile). Facebook and TikTok serve the same page either way → **CHECK**: tap them in the check-in |
| 6 | **Title and description** | PageSpeed SEO audits, or the home HTML | `<title>` present, ≤ 60 characters, names the business or service; meta description present | Title missing, generic ("Home", "Início"), or > 60 characters; meta description missing |
| 6a | One H1 on home | count `<h1` in the home HTML | Exactly 1 | 0 or more than 1 (fnp finding 6) |
| 6b | Image alt text | PageSpeed `image-alt` audit | Passes | Fails (fnp finding 7) |
| 7 | **Software age (WordPress only)** | HTML: `generator`, `ver=`; `curl -s -o /dev/null -w '%{http_code}' https://<domain>/readme.html`; `curl -s https://<domain>/xmlrpc.php`; compare with https://wordpress.org/download/releases/ | Core within the current major release | 2+ major versions behind, `/readme.html` answers 200, `/xmlrpc.php` answers "XML-RPC server accepts POST requests only" (fnp medium finding), or the `X-Powered-By` header shows a PHP branch php.net no longer patches (https://www.php.net/releases/active.php). Most hosts hide PHP: then it's only noted as "hidden" |
| 8 | **Default or abandoned content** | home HTML and `/?p=1`: "Hello world!", "Olá, mundo!", "em construção", date of the newest post | None of them, newest post < 6 months (or no blog; a post the home page doesn't link to doesn't count: Escola DOM's only post was from 2020 while its pages were edited in 2026-12) | "Olá, mundo!"/"Hello world!" or "em construção" published, or newest post > 6 months |
| 11 | **Domain expiry** | `.com.br`: `curl -s https://rdap.registro.br/domain/<domain>`; others: `curl -s https://rdap.org/domain/<domain>`; read the `expiration` event | Expires in > 60 days | ≤ 60 days, or expired/parked |
| 11a | Backups | not visible from outside | always **N/A** | — |

AI rules:
- PageSpeed needs a free API key: `PAGE_SPEED_INSIGHT_API_KEY` in the repo-root `.env` (or `$PSI_KEY`) (Google Cloud console, enable "PageSpeed Insights API", 25,000 queries/day). Without a key the shared quota is often used up (tested 2026-12-30: "Quota exceeded"). Fallback: `npx lighthouse <url> --form-factor=mobile --output=json --chrome-flags="--headless"` with the local Chrome. Its scores vary with the machine, so note "local" next to them.
- PageSpeed lab scores move ±15 points between runs on ad-heavy sites (fnp: runs of 33/46/56). If a score is within 10 points of the FAIL line (70), run it 3 times and use the median.
- From whois/RDAP, keep only the expiry date. The titular of a CPF-registered domain is personal data.
- Anything the AI can't read for sure (blocked request, site behind a captcha, JavaScript-only page) is **CHECK**, never a guess. On JavaScript apps (fewer than 50 words in the raw HTML), FAILs from checks 2c, 5, 6, 6a and 8 become CHECK (tested on wedance.live 2026-12-30).
- The draft findings follow "Picking the 3 findings" below, using only AI results. The manual check-in can replace them.

## Pass 2: manual check-in (about 8 min with a site, 5 without)

Run it after the AI pass, on your phone and in an incognito window. Open the lead's tracker row with the AI results next to you. The AI pass leaves this table as a to-do list on the lead's page: **ticked = PASS, unticked = FAIL**, with the reason in brackets ("not available" = it doesn't exist, e.g. no Maps profile). The last two items (confirm findings, set Audit/Stage) are actions, not checks.

| # | Check | Tool | PASS rule | FAIL rule | Time |
|---|---|---|---|---|---|
| 2 | **Mobile view** | Your phone | All of 2a–2e pass | Any one fails | 2 min |
| 2a | No sideways scroll | phone | Page fits the screen width | Horizontal scroll or cut-off text | — |
| 2b | Readable without zoom | phone | Body text readable at 100% | Need to zoom to read | — |
| 2c | One-tap contact works | phone: tap the link the AI found | WhatsApp or the phone app opens | Nothing opens, or the wrong number | — |
| 2d | Key info fast | phone | Prices or services, hours and address within 3 scrolls or 1 tap | Missing, or only inside an image | — |
| 2e | Nothing blocks the page | phone | No pop-up on load, or it closes with one tap | Pop-up can't be closed, or covers the contact button | — |
| 2f | Desktop view | computer browser | Layout loads whole | Blank blocks, overlapping or missing sections (screenshot it) | — |
| 9 | **Found on Google** | Google (incognito): `<business name> curitiba` and `site:<domain>` | Own site or Business Profile in the first 3 results; `site:` shows ≥ 1 page | Only Instagram/directories show, or `site:` returns 0 | 1 min |
| 10 | **Google Business Profile** | Google Maps, search the name | All of 10a–10e pass | Any one fails | 2 min |
| 10a | Exists and claimed | Maps | Profile exists, no "Reivindicar esta empresa" link | No profile, or the claim link shows | — |
| 10b | Site link | Maps | "Website" points to the working site (no-site leads: N/A) | Missing, or a dead/old site | — |
| 10c | Hours and phone | Maps | Hours set; phone matches the site/Instagram | No hours, or the phone differs | — |
| 10d | Photos | Maps | ≥ 5 photos posted by the owner | < 5 owner photos | — |
| 10e | Reviews | Maps (count also in the tracker's **GBP reviews**) | ≥ 10 reviews and newest < 6 months old | < 10 reviews, or newest > 12 months old | — |
| 12 | **Instagram link** | Instagram profile | Bio links to the site (no-site leads: to a page with services and prices) | No link, or only a bare WhatsApp/Linktree link | 30 s |
| — | **Resolve CHECKs** | browser | Turn every CHECK from the AI pass into PASS or FAIL | — | 1 min |
| — | **Confirm the 3 findings** | tracker row | Keep or swap the AI's draft findings using the full results. Take a screenshot of each finding you keep and add it to the lead's Notion page (phone app): the owner should be able to see it themselves. Then set **Audit** = `Checked`, confirm **Site state**, and move Stage to `2. Qualified`, and write your minutes in **Audit min** | — | 2 min |

Leads with no site: do only 9, 10 and 12, then pick the findings. Default product fit: 1 (footprint site), plus 5 if the profile is weak.

Notes:
- Checks 11a (backups) and the hosting plan can't be seen from outside. Don't use them as findings. Ask in the call: "Se o site sair do ar hoje, existe uma cópia recente? Quem faz?"
- Thresholds marked with Google's numbers (LCP 2.5 s / 4.0 s, CLS 0.1 / 0.25) are the Core Web Vitals limits. The others (≥ 5 owner photos, ≥ 10 reviews, review age) are our own heuristics: write down any that feel wrong and review them after the first 10 audits.
- Local Lighthouse scores (fallback when PageSpeed fails) are for sorting only. A number quoted in a message comes from PageSpeed; without one, drop the speed finding or run https://pagespeed.web.dev/ by hand in the check-in.

## Picking the 3 findings

1. List every FAIL.
2. Rank by business impact, top first:
   1. **Can't be found or contacted:** no site, no or unclaimed Business Profile, not on Google for its own name, broken WhatsApp/phone link, wrong phone on Maps.
   2. **Visitor sees a warning or a dead end:** "Não seguro", expired or expiring certificate, domain expiring, broken links, a social link to a dead profile (5a), a pop-up that blocks the page.
   3. **Bad on a phone:** Performance < 70 or LCP > 4 s, sideways scroll, key info missing or only in images.
   4. **Google can't read it:** title/description missing or generic, no H1, `site:` = 0, duplicate www/non-www.
   5. **Hidden risk:** no security headers, old WordPress, exposed readme/xmlrpc. At most 1 hidden-risk finding, and only to fill the third slot (old WordPress first; headers alone are too abstract).
   ("Olá, mundo!", "em construção" and a stale blog are visible: rank them at level 2.)
3. Take the top 3, **at most 2 from the same level**, so the message shows range.
4. Keep only findings the owner can check on their own phone in under a minute, apart from the one allowed hidden-risk finding.
5. Fewer than 3 FAILs: with 2, send 2. With 0–1, set **Site state** = OK and don't send the audit message: use the permission-first message (option A) or skip the lead. Never pad with a weak finding.
6. Write the product fit in the tracker: levels 1-3 on a weak site → product 2; no site or not worth fixing → product 1; level 1 Business Profile items → product 5 add-on.
7. Never state a number you didn't measure. Never say "hackeado", "vai cair" or "está perdendo X clientes".

## PT template: 3 findings into plain sentences

Use one sentence per finding: **what I saw** + **what it means for the business**. Pick from the bank below and fill the placeholders.

> 1. \<achado 1>
> 2. \<achado 2>
> 3. \<achado 3>

### Sentence bank (PT)

| Check | Frase |
|---|---|
| No site (9) | Quem procura "\<serviço> \<bairro>" no Google não encontra um site de vocês, só o Instagram. Quem não segue o perfil acaba indo para outro estúdio. |
| 10a unclaimed | O perfil de vocês no Google Maps ainda não foi assumido pelo dono. Qualquer pessoa pode sugerir mudanças no horário ou no telefone. |
| 10a missing | Não achei o \<estúdio> no Google Maps. É onde muita gente procura "\<serviço> perto de mim". |
| 10c phone/hours | No Google Maps o telefone/horário é diferente do Instagram. Quem liga pelo Maps pode não conseguir falar com vocês. |
| 10d/10e photos/reviews | O perfil no Google tem \<n> fotos e \<n> avaliações, a mais recente de \<mês/ano>. Para quem está escolhendo, parece um lugar parado. |
| 1 speed | No celular, o site leva cerca de \<x> segundos para mostrar o conteúdo principal (teste do próprio Google: \<nota>/100). Muita gente fecha antes disso. |
| 2a/2b mobile | No celular a página fica cortada / o texto fica pequeno demais e precisa dar zoom. |
| 2c contact | O botão de WhatsApp do site não abre a conversa. Quem quer marcar uma aula fica sem caminho. |
| 2d key info | Horários e preços só aparecem em imagem / não aparecem no site. O Google não lê e no celular fica difícil de ver. |
| 3 HTTPS | O navegador mostra "Não seguro" ao abrir o site. Muita gente sai na hora. |
| 3a certificate | O certificado de segurança do site vence em \<data>. Se não renovar, o navegador passa a mostrar um aviso de perigo. |
| 11 domain | O domínio \<domínio> vence em \<data>. Se não for renovado, o site e os e-mails param. |
| 5 links | Encontrei \<n> links quebrados na página inicial (por exemplo, \<qual>). |
| 5a social | O link do \<Instagram> no site leva a um perfil que não existe mais. Quem clica pode achar que o estúdio fechou. |
| 6 title | No Google, o site aparece com o título "\<título>", que não diz o que vocês fazem nem onde. |
| 6a/6b structure | A página não tem um título principal que o Google reconheça e as fotos não têm descrição. Isso atrapalha aparecer nas buscas. |
| 3b duplicate | O site abre em dois endereços diferentes (com e sem "www"). Para o Google são dois sites competindo entre si. |
| 4 headers | O site não usa as proteções básicas que os navegadores oferecem contra golpes comuns (cabeçalhos de segurança). |
| 7 old WordPress | O WordPress do site está desatualizado (versão \<x>). Versões antigas são o caminho mais comum para invasões. |
| 8 abandoned | Ainda tem a página de exemplo "Olá, mundo!" publicada / a última novidade do site é de \<mês/ano>. Passa a impressão de site abandonado. |
| 12 Instagram | O Instagram não tem link para um site com horários e preços. Quem chega pelo perfil precisa perguntar tudo por mensagem. |

Rules for the text: one line each, no jargon (no "LCP", "HSTS", "schema" in the message), quote the real number, no blame ("vi que", not "vocês erraram").

## Decided (grill session 2026-12-30)
- Performance < 70 is a FAIL; 70–89 neutral.
- Hidden risks: at most 1 of the 3 findings, only to fill the third slot.
- Owner photos ≥ 5 kept; reviews: < 10 or newest > 12 months is a FAIL.
- Page weight: a note for the call, never a finding. Footer © year dropped.
- Fewer than 3 FAILs: send 2; with 0–1, Site state OK and permission-first message or skip.
- Local Lighthouse scores never quoted in messages.
- Weekly cap: 8 leads. AI pass on up to 4 leads with a site, plus up to 4 no-site leads (manual only), so outreach is 8 first messages a week (check-in about 52 min).
- AI pass is the `/audit-pass` skill, run by hand at the start of the week. Results and screenshots live in the Notion tracker row; Stage changes only in the check-in.
