# Free site audit tool (PRIORITY rank 8, 10 h)

Notion: https://app.notion.com/p/43fd92dfb62981f78b3eca743ec6cb7c
Window: weeks 5–6 (from about 2027-01-25). Starts when rank 7 (serverless lead API) is deployed and about 10 manual audits are done (outreach gets there around week 4).

## Goal
- A local business enters its URL on payemastech.com and gets speed, SEO and mobile scores plus 3 findings in plain Portuguese. It's the lead magnet from `projects/payema-tech/consultancy-agency.md`.
- It automates the 15-minute manual audit (consultancy setup step 2), which was already tested by hand on focandonopositivo (`projects/focandonopositivo/seo-audit-2026-12-26.md`) and about 10 outreach leads.
- **Reuse, don't build:** Google's PageSpeed Insights API v5 runs Lighthouse for us. One call gives the performance, SEO, accessibility and best-practices scores, the Core Web Vitals, and every failed audit. The only custom check is one `fetch` of the site for HTTPS and security headers.
- **In scope:** an audit endpoint, a findings table in Portuguese, the form and report page (HTML), the lead hand-off, and a follow-up message template.
- **Out of scope:** crawling and broken links, Google Business Profile, backups, and the multi-page audit. Those stay in the manual and paid audit (product 2), and that gap is the reason to book a call.

## How it connects
```
 payemastech.com/auditoria (static page)           Lead API repo (rank 7, AWS Lambda)
 ┌──────────────────────────────┐  POST /audit   ┌─────────────────────────────────────┐
 │ form: URL, name, WhatsApp/   │ ─────────────▶ │ audit handler (new route)           │
 │       email, LGPD consent    │                │  1. validate + spam check (reused)  │
 │                              │                │  2. PSI API, strategy=mobile ──────────▶ Google PageSpeed
 │ report: 4 scores, LCP/CLS/   │ ◀───────────── │  3. fetch site: https + headers     │      Insights v5
 │ TBT, 3 findings, CTA ────────┼─▶ WhatsApp     │  4. findings.json → top 3 in PT     │
 └──────────────────────────────┘                │  5. save lead (source=audit-tool,   │
                                                 │     scores) via the lead code path  │──▶ lead store + Discord
                                                 └─────────────────────────────────────┘    (rank 7 / alerting)
                                                                   │ Human gets the lead
                                                                   ▼
                                                 follow-up template (PT) → outreach tracker
```
- **Audit flow:** form → `POST /audit` → PSI (mobile only; outreach targets phone users) plus one header fetch → map failed Lighthouse audit IDs to Portuguese findings → JSON → the page renders it.
- **Lead flow:** the same request stores the lead through the rank 7 code path, with `source=audit-tool` and the scores attached, so the Human sees the audit next to the contact. No second API and no second store.
- **Follow-up:** the Human sends the template with the 3 findings already filled in. The lead enters the tracker at stage 2 "Qualified", because the 15-minute audit is already done.
- **Where code lives:** the endpoint goes in the lead API repo, as a second route on the same deploy, secrets and CI. The `/auditoria` page goes in the company site repo (rank 6). This plan delivers it as one self-contained HTML file. Adding it to the site goes on the company site Notion page, not here.
- **Timeout:** a PSI mobile run takes about 10–30 s. If rank 7 sits behind API Gateway (29 s cap), serve this route from a Lambda Function URL instead (15 min cap), with a 60 s Lambda timeout and a 45 s PSI timeout.

## Who does what
**AI**: code, JSON and Portuguese copy that can be reviewed as a diff. **Human**: Google Cloud and AWS logins, secret values, judging whether a finding reads right to a business owner, and sending messages to leads.

## Phase 0: inputs (prerequisite, no new hours)
| Task | Owner | Why |
|---|---|---|
| Finish about 10 manual audits with the checklist, and keep each one's 3 findings in the outreach tracker | Human | Already counted in outreach (2 h/week). It shows which findings actually come up and which ones get replies |
| Create a Google Cloud API key restricted to the PageSpeed Insights API | Human | Google login. Without a key the API hits its quota (that happened in the fnp audit) |

## Phase 1: findings table (1.5 h)
| Task | Owner | Why |
|---|---|---|
| Write `findings.json`: Lighthouse audit ID (for example `render-blocking-resources`, `uses-optimized-images`, `meta-description`, `document-title`, `image-alt`, `viewport`, `is-on-https`) → Portuguese title, one line on what it costs the business, a priority weight, product fit (2 or 5). Plus 2 header entries (no HTTPS redirect, no security headers) | AI | Text and data. The seed list is the fnp audit's findings plus the most common findings from the 10 manual audits |
| Review the wording for a non-technical owner, and cut or merge entries | Human | Only the Human knows what got replies in outreach |

## Phase 2: audit endpoint (3.5 h)
| Task | Owner | Why |
|---|---|---|
| `POST /audit` in the lead API repo. Validate the URL (http/https only, public hostname, length cap) and reuse rank 7's validation and spam protection | AI | Code. Same patterns as rank 7 |
| Call PSI (`strategy=mobile`, the 4 categories, `locale=pt-BR`). Read the scores, LCP/CLS/TBT and the failed audits. Sort by weight × savings and keep the top 3 | AI | Code. PSI already has every Lighthouse check, so no custom performance or SEO logic |
| One `fetch` of the URL: does http redirect to https, and are HSTS, X-Content-Type-Options and X-Frame-Options present | AI | The only check PSI doesn't cover. It came up as High in the fnp audit |
| Store the lead (contact + URL + scores + top 3) through the rank 7 lead function, with `source=audit-tool` | AI | Reuses the lead store and the Discord notification. No new storage |
| One `node --test` file: a saved PSI JSON fixture (use the fnp one) → the expected top 3 | AI | Ranking is the only real logic. A fixture means no live API in the test |
| Add `PSI_API_KEY` to the Lambda's secrets and deploy through the rank 7 CI | Human | Secret value and AWS login |

## Phase 3: form and report page (2 h)
| Task | Owner | Why |
|---|---|---|
| One HTML file in Portuguese (form: URL, name, WhatsApp or email, LGPD consent checkbox). A loading state for up to 30 s. The report shows 4 score rings, 3 vitals with pass/fail, the 3 findings, and a WhatsApp CTA with the URL pre-filled | AI | Static HTML/CSS/JS, so it drops into the company site with no framework |
| Check it on a phone, against a slow site and an invalid URL | Human | Eyes on a real device |
| Task on the company site Notion page: add `/auditoria` and link it from the home page and the one-page offer | Human (Notion) | Cross-repo adoption, so it goes on that project's page, not in this plan |

## Phase 4: follow-up and verification (3 h)
| Task | Owner | Why |
|---|---|---|
| Follow-up WhatsApp/email template (PT) with placeholders for the 3 findings and the scores. Same tone as the consultancy message templates | AI | Copy |
| Run the tool on the 10 manually audited sites and compare its top 3 with the manual findings. Adjust the weights in `findings.json` | AI runs, Human judges | The AI can batch the runs. The Human decides whether the automated findings are as convincing as the manual ones |
| Fill in Notion Results (audits per month, calls booked) after 4 weeks live | Human | Real outreach numbers |

## Done when
- A real Curitiba site gets a report in under 30 s on a phone, and the Human gets the lead with its scores.
- On at least 7 of the 10 manually audited sites, the tool's top 3 match 2 or more of the manual findings.
- Monthly cost is about R$0 (the PSI free quota is 25,000 requests/day; Lambda is in the free tier).

## Open questions
- **Gate the report? Deferred (todo, 2026-12-27).** Show the scores to everyone and ask for contact details only for the 3 findings, or ask for contact details before running anything? Decide before Phase 3. Until then, the plan asks before (every run is a lead, and it limits abuse). It may lower conversion.
- **PageSpeed API key:** create it in a personal Google Cloud project. `gcloud` on this machine points at a work account.
- Cache results per URL for 24 h? Skipped for now. Add it if PSI quota or abuse becomes real.
- Desktop scores as well? Skipped (mobile only). Add them if leads ask.
