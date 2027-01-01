# Project priority ranking

Date: 2027-01-01 (updated from 2026-12-31)
Source: Notion page "Things to do Payema Tech's"
Goal: close every non-learning ticket by **2027-02-26** (9 weeks, 2026-12-28 to 2027-02-26).
Budget: about 15 h/week, about 135 h in total. About 3–4 h/week goes to learning, which leaves about 100 h for tickets.
Rank order is work order. Hours are rough estimates. Fix them as real numbers come in.

## Done

| Project | Closed |
|---|---|
| focandonopositivo manual DB backup | 2026-12-25 |
| Consultancy: offer and target customer defined (step 0) | 2026-12-26 (`projects/payema-tech/consultancy-agency.md`) |
| andrespayema.com issues 001-020 | 2026-12-26 |
| Alerting for scheduled scripts and deploys | 2026-12-27 (`projects/alerting.md`). The missed-run check and the exit-code fix moved to rank 1 |
| wedance.live upgrade (archive routes, new home page, SEO, tech review) | 2026-12-27 (`projects/wedance/upgrade.md`). Lighthouse on prod is 100/100/100/100 on `/`. The follow-ups are rank 20 |
| cadamuroxpayema upgrade (/wedding-dinner move, tech review) | 2026-12-28 (`projects/cadamuroxpayema/upgrade.md`). Prod verified; npm audit 0; Lighthouse mobile perf 98. Finance route/pages stay rank 10 |
| focandonopositivo: verify first backup run (rank 1) | 2027-01-01 (`projects/focandonopositivo/upgrade.md`). First cron run ok (136 s, 26 tables, drive=ok), healthchecks up, ERR trap exits 1 |

## Close by 2027-02-26

| Rank | Week | Project | Est. | Starts when / depends on | Why here |
|---|---|---|---|---|---|
| 2 | 5 | andrespayema.com: HSTS max-age to 31536000 (issue 010) | 5 min | **Date: around 2027-01-26** | Waits for the shorter HSTS test period to finish. |
| 3 | 1–3 | Consultancy setup | 11 h | Nothing. **Target close 2027-01-15** (accountant's contract review) | Steps 1, 2, 4, 5 of `projects/payema-tech/consultancy-agency.md` = "ready to sell". Close list in `projects/payema-tech/consultancy-setup.md` (split 2026-12-31). Clients take weeks to arrive, so this goes first. |
| 4 | 2–8 | Consultancy operations | about 2 h/week (14 h) | **Starts 2027-01-04**, even if rank 3 is still open. LGPD papers due 2027-01-18 | `projects/payema-tech/consultancy-operations.md`: weekly outreach (8 leads/contacts), LGPD before week 3, GBP growth, first-client items. Split from rank 3 on 2026-12-31. |
| 6 | 3–4 | Company site | 10 h | Starts by week 3 even without clients | "After 1–2 clients" might not happen inside the window. The fnp backup and SEO audit already give it a first case study. |
| 7 | 4–5 | Serverless lead API | 6 h | L2 video, rank 6 contact page | The site's form needs it. |
| 8 | 5–6 | Free site audit tool | 10 h | Rank 7, about 10 manual audits (outreach gets there by about week 4) | Automates an audit already tested by hand. |
| 9 | 6–7 | Finance API for Cadamuro | 10 h | L2 video, rank 7 patterns | Reuses the serverless and auth patterns. |
| 10 | 7–8 | cadamuroxpayema hidden finance pages | 5 h | Rank 9 | |
| 11 | 8 | Claude Code workflow kit | 5 h | A few templates stable | Small, so it closes out the window. |

Total: about 71 h left (incl. rank 4's 14 h) (wedance, cadamuroxpayema upgrade and the fnp backup check are done). That leaves about 29 h of buffer for slips, client work, or pulling in rank 12+.

## After 2027-02-26

Moved past the window by decision on 2026-12-27. Pull one in early if the buffer allows or its dependency shows up.

| Rank | Project | Est. | Starts when |
|---|---|---|---|
| 12 | andrespayema.com round 2 | 8 h | Nothing. The current state is enough for now. 021 PT/ES, 022 booking link, WhatsApp link to the company number, 024 mobile perf, 015 (add the success/failure steps from `projects/alerting.md` to the deploy workflow), 023/006 smoke after deploy, sitemap, 018 CV. |
| 13 | focandonopositivo: PHP upgrade + migration to GCP or AWS | 10 h | Nothing. The current state is enough for now. One job: PHP is upgraded on the new server. Includes the files backup and moving the backup cron. |
| 14 | focandonopositivo: SEO metadata fixes | 3 h | Rank 13. Audit 62/100: noindex tags, duplicate OG, titles, H1s, alt text. |
| 15 | focandonopositivo: security and functionality fixes | 3 h | Rank 13. Audit 69/100: non-www redirect, duplicate andrespayema.com host, security headers, xmlrpc, re-enable updates. |
| 16 | focandonopositivo: performance (Core Web Vitals) | 2 h | Rank 13 (brings HTTP/2). Lighthouse mobile 46. Re-baseline on the new host first. |
| 17 | Booking and reminders app | 30 h+ | A pilot client and the MySQL revamp (L1) |
| 18 | Small-business sales dashboard | 15 h | A data source, which a client would provide |
| 19 | Invoice and document processor | 10 h | The Alternative CLI works (L4) |
| 20 | wedance.live hardening (round 2) | 13 h | Nothing. `projects/wedance/hardening.md`: CI + e2e, Vue stable pin + audit, CSP/HSTS, per-page OG prerender, Bootstrap trim, Day page WebP, styling. Pull in early if the buffer allows. |
| 21 | Event sites for studios (product 7) | 8 h template, then about 3 h per event | A studio asks for one, or the buffer allows. `projects/payema-tech/event-sites.md`: template from the wedance raffle (tickets, Pix, WhatsApp receipt, schedule). Added 2026-12-30. |
| 22 | Hosting comparison (static + PHP) | 3 h | **Date: by 2027-04-15** (before HostGator Baby renews 2027-05-02). `projects/payema-tech/hosting-comparison.md`: Cloudflare/Netlify/Vercel vs Firebase, HostGator vs Hostinger/VPS, Stage 2 check of `infrastructure-proposal.pdf`. Moved out of rank 3 on 2026-12-31. |
| 23 | chapter-alert: new manga chapters to Discord | 6 h (5.5 AI + 0.5 Human) | Nothing. `projects/chapter-alert/plan.md`: Laravel 12 API + MangaUpdates RSS + #manga webhook, laptop cron. Closes Impossible List items (PHP 8.4/Laravel, Pest, OpenAPI, Redis). Personal tool, so buffer work. Added 2027-01-01. |

## Learning (ongoing, no deadline)

| Rank | Project | Note |
|---|---|---|
| L1 | MySQL revamp | SQL injection, Eloquent vs raw MySQL. Freshest interview gap. Unblocks rank 17. |
| L2 | Serverless Lambda video | **Due by end of week 3**, because ranks 7 and 9 wait on it. |
| L3 | NeetCode Phase 1 → 2 → 3 | A few problems a week, to fill leftover time. |
| L4 | Claude Code basics, Alternative CLI | Alongside other work. Unblocks rank 19. |
| L5 | TypeScript, PHP, React repos, Interview knowledge | In the background. |

## Order logic

Dated items go first, so they don't get missed. Consultancy setup comes next because client lead time is the slowest part of the plan. wedance and cadamuroxpayema are cheap, and the finance pages build on them. Then come the two dependency chains, in fixed order: company site → lead API → audit tool (6–8), and Lambda → finance API → finance pages (L2, 9–10). focandonopositivo and andrespayema.com have no time constraint, and their current state is enough, so they wait after the window unless the buffer frees up. Projects that wait on a client or a learning item go last.
