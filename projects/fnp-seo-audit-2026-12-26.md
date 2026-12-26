# focandonopositivo.com.br: SEO and functionality audit (2026-12-26)

Baseline before the PHP upgrade and host migration. Read-only audit of every link on the home page (43 links, 26 internal HTML pages), one level of link crawling (831 URLs checked), and local Lighthouse 12 runs (the PageSpeed API was over its daily quota).

## Score: 59/100

| Area | Score | Source |
|---|---|---|
| SEO metadata | **62**/100 | metadata agent |
| Functionality and security | **69**/100 | functionality agent |
| Performance (Lighthouse, mobile home, median of 3) | **46**/100 | Lighthouse agent |
| **Overall (unweighted mean)** | **59**/100 | |

### Lighthouse (lab data, local headless Chrome)
| Page | Form factor | Perf | A11y | BP | SEO | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| Home | mobile (median, runs 33/46/56) | 46 | 86 | 77 | 92 | 6.1s ✗ | 0.072 ✓ | 610ms ✗ |
| Home | desktop | 65 | 86 | 77 | 92 | 2.1s ✓ | 0.232 ✗ | 21ms ✓ |
| Ferreirinha post | mobile | 42 | 95 | 77 | 100 | 6.1s ✗ | 0.263 ✗ | 307ms ✗ |
| COP30 post | mobile | 32 | 95 | 77 | 100 | 4.9s ✗ | 0.520 ✗ | 482ms ✗ |

TTFB is about 170ms, so the server is not the bottleneck. Mobile page weight varies from 2.9 to 6.6 MB between runs, mostly because ad creatives change (one was 1.9 MB). A separate run gave mobile 59. Expect ±15 points of noise from the ads.

## Findings by severity

### High
1. **No security headers.** None of HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy or Permissions-Policy is sent.
2. **Duplicate hosts serve the site.**
   - `https://focandonopositivo.com.br/` returns 200 instead of redirecting to www. `http://` non-www goes only to the https non-www URL.
   - `www.focandonopositivo.andrespayema.com` serves a full indexable copy of the site.
   - Canonical tags point to the real www domain, which limits the damage.
3. **Every post has two conflicting sets of Open Graph tags.** The theme (foodica) prints its own og:* tags after Yoast's: tagline as description, 150x150 thumbnail as image.
4. **1,147 thin tag archives are indexable and in the sitemap.** They have no meta description and about 3 posts each.
5. **The default "Hello world!" post is published** and in the sitemap.
6. **The H1 structure is broken.**
   - No H1 on home, the categories, the author page or the pagination pages (the archive name is in an H2).
   - 4 posts have 2–4 H1s.
7. **Almost every image has `alt=""`.** Only the logo has alt text.
8. **14 of 26 titles are over 60 characters**, 2 of them over 100 (cop30, lixo-plastico).
9. **Mobile performance is poor.**
   - Render-blocking CSS and JS cost about 2–2.6s: jQuery, jquery-migrate, dashicons, Elementor CSS, theme CSS, AddToAny.
   - Images could save 0.7–1.2 MB: no WebP, no lazy loading, two 335 KB PNG thumbnails.
   - Ads and Google scripts take most of the 6–7s of main-thread work.
   - The server only speaks HTTP/1.1.
   - Static files are cached for 1 day only.
10. **The software is stale.** Updates are disabled, Site Kit 1.134.0 is about 2 years old (estimate), and MySQL 5.7 is below the 8.0 that WordPress recommends.

### Medium
- 9 pages have no meta description (6 categories, the author page, /sobre-nos/). Home, /page/2/ and /page/33/ share the same 31-character tagline.
- Home and archive pages have no og:image. The hallaca and Ilha do Mel posts have og:images below 1200x630.
- Author, pagination and /category/uncategorized/ pages are indexable.
- 6 broken links in post content:
  - /sobre-nos/:
    - three links with a double scheme (`http://Https://…`)
    - one www link missing `https://`
    - one email address missing `mailto:`
  - /turismo-ecologico-3-destinos-imperdiveis/: one link whose href is a whole sentence
- XML-RPC is enabled. readme.html and license.txt are exposed. The core version leaks through ver=7.0.9 on the login assets and the Google Fonts URL.
- No new content in about 3.5 months. The newest original post is "Como criei LIA" (2026-04-05).
- Accessibility: low colour contrast, focusable elements inside aria-hidden, invalid list markup, headings out of order, non-descriptive link text.
- English-language browsers are machine-translated automatically (gtranslate).

### Low
- `/?author=1` returns 500 instead of 403.
- The Facebook profile link uses the old URL and returns 400 in a browser.
- Organization schema has no `sameAs` (Instagram exists). The 5-acoes post lacks dateModified.
- Only `twitter:card` is set; the other Twitter tags fall back to OG.
- Compression is gzip only (no brotli), and the Content-Type header has no charset.
- The TLS certificate expires 2027-02-07; Let's Encrypt should renew it automatically.

## What is fine
- All 26 pages return 200 and every redirect is a single hop.
- A random slug and /page/34/ return real 404s.
- Search, feeds (valid XML), pagination and archives all work.
- Canonicals are self-referencing everywhere, and no page is accidentally noindex.
- robots.txt is clean and references `/sitemap_index.xml`. The post sitemap has 336 URLs: home plus the 335 posts.
- The Yoast JSON-LD is valid and complete (Article, Organization, WebSite, BreadcrumbList).
- TLS 1.3, no mixed content, no PHP version leak, 0 console errors.
- User enumeration is blocked (/wp-json/wp/v2/users returns 401).
- Posts have 452–801 words each, so none are thin.
- gtranslate runs in the browser only and creates no duplicate URLs.

## Quick wins (low effort, before migration)
1. Unpublish "Hello world!".
2. Set tags, author archives and /category/uncategorized/ to noindex in Yoast, which also removes them from the sitemap.
3. Redirect non-www to www with a 301 in .htaccess, and remove or redirect the andrespayema.com subdomain copy.
4. Remove the theme's OG output (foodica option or a filter) so only Yoast's tags remain.
5. Fix the 6 broken links on /sobre-nos/ and the turismo-ecologico post.
6. Add meta descriptions to the 6 categories and /sobre-nos/, and give the home page a real description and og:image.
7. Add security headers in .htaccess (HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy) and block xmlrpc.php.
8. Shorten the titles over 60 characters, starting with the two over 100.

## Bigger items (fold into PHP upgrade or migration)
- Fix the H1s: patch the theme so archive titles are H1, and change in-post H1s to H2.
- Add alt text to images in bulk.
- Performance: a caching or optimisation plugin (defer JS, critical CSS, WebP, lazy loading), HTTP/2 from the new host or Cloudflare, longer cache lifetimes for static files, and drop dashicons, emoji and jquery-migrate for visitors.
- Review how many ad slots the site runs and how heavy they are.
- Re-enable updates after the PHP upgrade.

## Raw data
Scratchpad (temporary): `/tmp/claude-1000/-home-jarvis-Documents-Personal-payemas-tech-projects/9cad93e7-8597-4466-ae6a-9defb7b6114e/scratchpad/`
- `meta/`: per-page metadata (report.md, rows.json, sitemaps)
- `func/`: crawl results, headers, performance data
- `lh/`: Lighthouse HTML and JSON reports
