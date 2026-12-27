# Project priority ranking

Date: 2026-12-26 (updated from 2026-12-25)
Source: Notion page "Things to do Payema Tech's"
Assumes 2-3 hours available today. Ranked by dependencies, effort, then freshness of the need.

## Today

| Rank | Project | Task for today | Why |
|---|---|---|---|
| 1 | MySQL revamp | SQL injection and Eloquent vs raw MySQL | Came from the latest interview, so it is the freshest gap. About 2 hours and depends on nothing. |
| 2 | focandonopositivo upgrade | ~~Take a manual DB backup and copy it off the server (about 1 hour)~~ Done 2026-12-25 | A live site with no backup is the only data-loss risk on the list. Depends on nothing. |
| 3 | Consultancy | ~~Write the offer and target customer (30 min)~~ Done 2026-12-26 (6 products, Curitiba, client workflow in `projects/consultancy-agency.md`). Next: investigation, competitor prices, hosting and lead volume (about 4 h) | Final prices wait on the investigation. Outreach can start without the company site. |
| 4 | andrespayema.com remaining issues | ~~List the open repo issues on the page (15 min)~~ Done 2026-12-26 (issues 001-020 cleared, page moved to Done) | Cheapest win for recruiters. New issues moved to rank 27. |
| 5 | NeetCode Phase 1 | Arrays & Hashing, a few problems | Fills leftover time (including the 15 min freed by rank 4), and the repo already exists. |

## Later

| Rank | Project | Starts when | Why |
|---|---|---|---|
| 6 | Serverless Lambda | Watch the video, when time allows | Short, and prepares the lead API and the finance API. |
| 7 | Alerting for scheduled scripts and deploys | ~~Build it~~ Done 2026-12-27. Left: confirm the missed-run check after the 2027-01-01 run | Discord `#alerts` for errors, healthchecks.io for missed runs. Interfaces: `scripts/lib/alert.sh` (shell) and `.github/actions/discord-alert` (GitHub). Used by the fnp backup. Other projects adopt it from their own pages. Plan: `projects/alerting.md`. |
| 8 | focandonopositivo upgrade (rest) | 2027-01-01 | ~~Monthly backup automation~~ Done 2026-12-25 (cron, Google Drive). ~~SEO audit~~ Done 2026-12-26. Left: verify the first cron run on 2027-01-01. Files backup, PHP upgrade and hosting moved to rank 23. |
| 9 | Company site | After the first 1–2 consultancy clients | Unblocked (offer done), but a one-page offer covers outreach for now. Base for the other company projects. |
| 10 | Serverless lead API | After the site's contact page exists | The site's form needs it. |
| 11 | Free site audit tool | After the API is deployed and the manual audit checklist has been used on about 10 leads | It sends leads to the API, and automates an audit that has already been tested by hand. |
| 12 | wedance.live upgrade | Before the next event is announced | Mostly route moves into /archived/2026 plus a new home page. Move it up if an event date is set. |
| 13 | cadamuroxpayema upgrade (/wedding-dinner move, tech review) | After wedance | Cheap, and the finance pages build on the new routes. |
| 14 | Finance API service for Cadamuro | After the Lambda video and lead API | Reuses the serverless and auth patterns. |
| 15 | cadamuroxpayema hidden finance pages | After the finance API exists | Blocked by rank 14. |
| 16 | Booking and reminders app | January, with the roadmap's backend phase | Strongest resume piece, but needs a pilot client and the MySQL revamp done first. |
| 17 | NeetCode Phase 1, then 2, then 3 | Ongoing, a few problems a week | Steady practice, not urgent. |
| 18 | Small-business sales dashboard | After the company site | React project 2, needs a data source. |
| 19 | Claude Code basics, Alternative CLI | Alongside other work | Learning projects with no deadline. The CLI needs real projects to test on. |
| 20 | Invoice and document processor | After the CLI works | Depends on the Alternative CLI. |
| 21 | Claude Code workflow kit | After a few templates are stable | Adds visibility, not income. |
| 22 | TypeScript repo, PHP repo, React repo, Interview knowledge | Ongoing | Continue in the background, no deadlines. |
| 23 | focandonopositivo: PHP upgrade and migration to GCP or AWS | Later | Upgrade and move are one job: PHP is upgraded on the new server, not in place. Goal is minimal maintenance. Ranks 24-26 wait on it. |
| 24 | focandonopositivo: SEO metadata fixes | After the migration (rank 23) | From the 2026-12-26 audit (metadata 62/100). Noindex tags, duplicate OG, titles, H1s, alt text. Pushed down by decision. |
| 25 | focandonopositivo: security and functionality fixes | After the migration (rank 23) | Audit 69/100. Non-www redirect, duplicate andrespayema.com host, security headers, xmlrpc, re-enable updates. |
| 26 | focandonopositivo: performance (Core Web Vitals) | After the migration (rank 23, brings HTTP/2) | Lighthouse mobile 46. Re-baseline on the new host first. |
| 27 | andrespayema.com new repo issues (round 2) | Later | Open: 021 PT/ES translations, 022 booking link, 024 mobile performance, 015 deploy notifications (use the rank 7 GitHub action). Leftovers: smoke after deploy (023, 006), submit sitemap, HSTS to 31536000 around 2027-01-26 (010), CV review (018). Pushed down by decision. |

## Order logic

The offer and the MySQL topic come first because other work waits on them or an interview showed the gap. The focandonopositivo backup jumps ahead because it removes a data-loss risk in an hour. The company site, API and audit tool form a chain, and so do the finance API and the Cadamuro finance pages, so their order is fixed. Everything that depends on a client or an unfinished tool goes last.
