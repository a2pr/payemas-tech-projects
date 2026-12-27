# wedance.live upgrade

Notion: https://app.notion.com/p/441d92dfb62981be9745e7216fcd301f
Repo: `~/Documents/Personal/wedance` (github.com/a2pr/wedance), Firebase project `wedance-fd9d4`
Rank 4 in `docs/PRIORITY.md`, 5 h. Moves to the top if an event date is set.
Status: **closed 2026-12-27**, deployed to prod. Results are at the bottom.

## Goal
- The 2026 season (lottery `/blo`, schedule `/programacao`) lives under `/archived/2026/...`. Old links still work.
- `/` becomes a real home page with new art and event photos.
- SEO and a short tech review are done, and the numbers go into the Notion "Results" section.
- Out of scope: new event or lottery features. Fixes the tech review finds become their own Notion tasks unless they take under 15 min.

## How it connects
Static Vue 3 SPA (Vite, vue-router history mode, Bootstrap), built to `dist/`, served by Firebase Hosting. Firebase rewrites every path to `index.html`, and the router picks the view.

```
 old link (WhatsApp, Instagram, Google)
   /blo?seller=X&ticket=2 ─┐
   /programacao ───────────┤ firebase.json "redirects" (301, crawlers + scrapers)
                           ▼
   /archived/2026/lottery?seller=X&ticket=2   → LotteryView.vue  (unchanged code)
   /archived/2026/events                      → EventsScheduleView.vue
   /                                          → HomeView.vue (rewritten: art + photos via vite-imagetools)
   anything else                              → router catch-all → /
```

- **Two redirect layers.** `firebase.json` `redirects` (301) is what Google and link previews see. A router `redirect` entry for each old path covers `npm run dev` and in-app navigation. One line each.
- **Query strings must survive.** Sellers shared `/blo?seller=…&ticket=…` links (`src/constants/lotteryQueryParams.ts`). Check after deploy that the 301 keeps them.
- **Meta tags.** `index.html` has static title, canonical and OG tags for **/blo**. Every page shares them, and WhatsApp/Instagram previews don't run JS, so `wedance.live` currently previews as "Rifa Wedance — BLO 26". The fix: generic Wedance tags in `index.html`, plus a per-route title and canonical set from route `meta` (views already set `document.title` in `onMounted`).
- **Internal links.** `HomeView.vue` → `/programacao` and `EventsScheduleView.vue` → `/` are the only hardcoded paths. Use named routes (`{ name: 'events-schedule' }`) so they survive the move.
- **Repo rules** (`wedance/.claude/CLAUDE.md`): AI needs approval before changing code. Design notes go in `wedance/designs/*.md`. Only the Human commits, pushes and deploys to Firebase. New strings go in `src/constants/*`.

## Phase 0: Prep (15 min)
| Task | Owner | Why |
|---|---|---|
| Merge `after-blo` (2 commits ahead of `main`) or decide which branch is the base | Human | Branch decisions and git are human-only |
| Commit `src/assets/images/winners.jpeg`. `LotteryHeroSection.vue` imports it but it is untracked, so a clean checkout won't build | Human | Same |
| Gather new art and event photos into `wedance/designs/references/2027-home/` | Human | AI can't make the photos. Blocks Phase 2 |

## Phase 1: Archive routes (1 h)
| Task | Owner | Why |
|---|---|---|
| Write `designs/<date>-archive-2026-routes.md`: route table, redirects, meta approach | AI | The repo's rule says design comes before code. Mechanical |
| Router: `/archived/2026/lottery` and `/archived/2026/events`, plus redirect entries for `/blo` and `/programacao`. Switch internal links to named routes | AI | Small mechanical change once approved |
| `firebase.json` `redirects` 301 for both old paths | AI | Same |
| `public/sitemap.xml`: `/`, the two archived URLs, new `lastmod` | AI | Same |
| Archive banner on both views ("Edição 2026, encerrada") and a link back to `/` | AI | So visitors don't try to pay for a finished lottery (draw was 10/10/2026). Text in constants |
| Approve the design note and review the diff | Human | Repo rule |

## Phase 2: New home page (2 h)
| Task | Owner | Why |
|---|---|---|
| Decide the home content: hero art, photo gallery, Instagram/WhatsApp CTA, "Arquivo 2026" link | Human | Product decision. Needs the Phase 0 assets |
| Build `HomeView.vue` from the assets. Images through vite-imagetools (`?w=…&format=webp`, `srcset`), lazy-load below the fold | AI | Same pattern as the lottery page, which `designs/2026-09-23-blo-page-performance-audit.md` covers |
| Replace the `/blo` tags in `index.html` with generic Wedance ones, add a new `og-image.png`, set per-route title and canonical from route `meta` | AI | Fixes the wrong link preview |

## Phase 3: SEO check and tech review (1.5 h)
| Task | Owner | Why |
|---|---|---|
| Lighthouse (mobile) on `/` and one archived page with `npm run build && npm run preview`. Check titles, canonical, OG, and add Organization JSON-LD on `/` | AI | Can be scripted with playwright-cli (the repo's choice) |
| Tech review, report only, in `designs/<date>-tech-review.md`: `vue: "rc"` pin and 13 overrides (move to stable 3.x?), outdated deps, vitest coverage (no specs today), Firebase headers (no CSP or HSTS, cache rules OK), unused `DayView.vue` | AI | Reading and reporting. Upgrades are risky, so they become follow-up tasks |
| Decide which findings to fix now and which go to Notion as tasks | Human | Budget call |

## Phase 4: Ship (30 min)
| Task | Owner | Why |
|---|---|---|
| `npm run build:prod`, `firebase deploy --only hosting` | Human | The repo forbids AI deploys |
| Smoke test: `/`, both archived URLs, `curl -sI wedance.live/blo?seller=x` shows a 301 that keeps the query, WhatsApp preview of `/` | AI + Human | AI runs the curl checks, Human checks the phone preview |
| Fill in Notion Results: live URL, Lighthouse score, review findings | Human | Notion is read-only for this plan |

## Decisions (2026-12-27)
- No 2027 event date yet. Rank 4 stays where it is. If a date is set, it moves to the top.
- We supply the new art and photos. Phase 2 still waits on them.
- The archived lottery keeps its payment and PIX section as it is. It only gets the archive banner.

## Results (2026-12-27)
Live: https://wedance.live. Details: `wedance/designs/2026-12-27-tech-review.md`.

Lighthouse on production:

| Page | Perf | A11y | BP | SEO | Load |
|---|---|---|---|---|---|
| `/` phone | 100 | 100 | 100 | 100 | 1.7 s |
| `/` desktop | 100 | 100 | 100 | 100 | 0.4 s |
| `/archived/2026/lottery` phone | 99 | 100 | 100 | 69* | 1.3 s |

\* Expected. `/archived/**` is `noindex` on purpose (`X-Robots-Tag` header plus the router's robots meta), so `is-crawlable` fails.

Prod smoke test (AI, `curl`):
- `/blo?seller=x&ticket=2` → 301 to `/archived/2026/lottery?seller=x&ticket=2`. The query survives.
- `/programacao` → 301 to `/archived/2026/events`.
- `/`, `/archived/2026/lottery`, `/archived/2026/events` return 200.
- `/` has the generic Wedance title, canonical, OG title and Organization JSON-LD.
- The WhatsApp preview of `/` is still the Human's check.

Tech review: the 3 a11y fixes are done, and there are 16 vitest specs, all passing. The router spec caught a real bug: seller links on a query-only change. The open items moved to `hardening.md` (rank 20).
