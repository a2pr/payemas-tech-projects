# chapter-alert: Laravel API that posts new manga chapters to Discord

A small Laravel 12 API (new repo `~/Documents/Personal/chapter-alert`, GitHub `a2pr/chapter-alert`). You follow
titles through the API. A laptop cron checks MangaUpdates every 3 hours and posts to a Discord webhook when a followed
title has a new chapter. Reddit is not used. It's tracked as a Payema Tech project: `projects/chapter-alert/plan.md`,
a Notion page, and a PRIORITY.md rank.

Notion: https://app.notion.com/p/448d92dfb62981909c62e873df307f86
Status: planned 2027-01-01, not started.

## Context
- manga-tracker (`manga-record/manga-tracker`) only logs chapters read. Finding out about new chapters is manual, and
  Reddit blocks crawling.
- Checked 2027-01-01: MangaDex has **no chapters** for licensed titles (One Piece feed was empty). MangaUpdates needs
  no key and covers official and scan releases:
  - search: `POST https://api.mangaupdates.com/v1/series/search` `{"search":"one piece","perpage":5}` → `series_id` (One Piece = `55099564912`)
  - releases: `GET https://api.mangaupdates.com/v1/series/{series_id}/rss` → `<item><title>One Piece c.1202</title><description>Viz, MANGA Plus</description>`
- Decided with the user: webhook only (no bot), laptop cron, repo name `chapter-alert`, tracked in Payema Tech.

## How it connects
```
 you (curl) ──HTTP──▶ chapter-alert API (php artisan serve, 127.0.0.1)
                        │  POST /api/series  ──▶ MangaUpdates series/search
                        ▼
                      sqlite: followed_series
                        ▲
 laptop cron ──▶ php artisan schedule:run ──▶ series:check (every 3 h)
                        │  GET series/{id}/rss per row
                        ├─ new chapter ─▶ Discord #manga  (MANGA_WEBHOOK_URL)
                        ├─ run failed  ─▶ Discord #alerts (DISCORD_WEBHOOK_URL, same channel as scripts/lib/alert.sh)
                        └─ run ok      ─▶ healthchecks.io ping (missed-run alert, same pattern as fnp-backup)
```
It reuses the alerting setup from `projects/alerting.md` and the laptop-cron memory, using native Laravel hooks
(`->onFailure()`, `->pingOnSuccess()`) instead of sourcing the bash helper. manga-tracker isn't touched. Linking the
two later is a task for manga-tracker, not this plan.

## Phase 1: Scaffold (AI, 0.5 h)
- `composer create-project laravel/laravel chapter-alert` with the sqlite default. Enable API routes by hand with
  `api: __DIR__.'/../routes/api.php'` in `bootstrap/app.php` `withRouting`. Skip `install:api`/Sanctum: the API only
  listens on localhost.
- `.env.example`: `MANGA_WEBHOOK_URL=`, `DISCORD_WEBHOOK_URL=`, `HC_PING_URL=`. Read them in `config/services.php`.

## Phase 2: Follow titles via the API (AI, 1.5 h)
- Migration `followed_series`: `id, title, mu_series_id (bigint unique), latest_chapter (string null), checked_at (timestamp null), timestamps`.
- Model `FollowedSeries` (fillable).
- `app/Services/MangaUpdates.php`, two methods using `Http::retry(2, 500)->timeout(10)`:
  - `search(string $q): array` returns `[series_id, title, year, url]`
  - `latest(int $id): ?array` loads the RSS with `simplexml_load_string`, takes the first item, runs
    `/c\.([\d.]+)/`, and returns `[chapter, groups]`
- `routes/api.php` (closures, no controller for four routes):
  - `GET /api/search?q=` passes through to `search` so you can pick an id
  - `POST /api/series {mu_series_id}` fetches the title and the current `latest()` as a **baseline, with no
    notification**, then saves (422 if already followed)
  - `GET /api/series`, `DELETE /api/series/{id}`

## Phase 3: Check and notify (AI, 1.5 h)
- `routes/console.php`: `Artisan::command('series:check', ...)`. For each row, call `latest()`. Notify only when the
  new chapter number is **greater than** the stored one, compared as floats, so reordered or re-uploaded items don't
  notify twice. Then save `latest_chapter` and `checked_at`. If one series fails, log it and move on to the next.
- Discord message: `Http::post(config('services.discord.manga'), ['content' => "📖 **{title}** c.{chapter} ({groups})\n{url}"])`.
- `Schedule::command('series:check')->everyThreeHours()->onFailure(fn) /* post to #alerts */ ->pingOnSuccess(env HC_PING_URL)`.

## Phase 4: Test, OpenAPI, Redis (AI, 1.5 h)
- `tests/Feature/SeriesCheckTest.php` (Pest) with `Http::fake()`:
  1. a row at 1201 with a feed at `c.1202` sends one Discord post and stores 1202
  2. the same feed again sends no post
  3. `POST /api/series` stores the baseline and sends no post
- `php artisan test`
- `openapi.yaml` + lint; `CACHE_STORE=redis` with search cached.

## Phase 5: Go live (Human, 0.5 h)
Human, because these steps need your Discord, healthchecks and crontab accounts.
- `#manga` already exists. Copy its webhook URL into `.env`, then create the healthchecks check (3 h period, 1 h grace).
- Add the crontab entry `* * * * * cd ~/Documents/Personal/chapter-alert && php artisan schedule:run >> storage/logs/cron.log 2>&1`.
- Follow 2–3 real titles with curl and confirm a post on the next release.
- Create the GitHub repo `a2pr/chapter-alert` and commit (no AI commits).

## Impossible List skills it covers
Source: Notion "Roadmap to working on Imposible list" (PDF, 2026-12-19). These are small add-ons that keep the project
simple while closing roadmap items:
| Roadmap goal | How chapter-alert covers it | Cost |
|---|---|---|
| PHP 8.4 / current Laravel (Phase 1) | New app on PHP 8.4.1 + Laravel 12 | free |
| PHPUnit or Pest tests (Phase 1) | Phase 4 tests written in **Pest** | free |
| OpenAPI 3.x (Phase 1, Swagger item) | `openapi.yaml` (3.1) for the 4 endpoints, checked with `npx @redocly/cli lint` | 0.5 h |
| Redis (Phase 1, three items) | `Cache::remember` on `/api/search` for 1 day, with the Redis cache store (`redis` service on the laptop) | 0.5 h |
| Discord bot, manga Chrome ext., mobile app (Breadth) | Not done here. chapter-alert becomes the backend that these build on later | later |

## Phase 0: Tracking (AI, done 2027-01-01)
- Roadmap Notion page has a "Related projects" section that links this project and its four skills. New projects
  that close roadmap skills get a line there.
- Notion page created under "Things to do Payema Tech's".
- PRIORITY.md rank 23 (after the window, pull into the buffer if time allows).

## Skipped
Skipped: a Discord bot or slash commands, auth, Docker, and the Reddit source. Add auth and Docker if it ever leaves
the laptop. Add the bot if curl gets annoying.

## Verification
- `php artisan test` passes (the 3 cases above).
- By hand: `php artisan serve`, then `curl -X POST localhost:8000/api/series -d mu_series_id=55099564912`, then set
  `latest_chapter` one below in tinker, then `php artisan series:check`, and a post appears in #manga.
- Point the webhook at a bad URL and run `schedule:run` once to force a failure: #alerts gets the message.
