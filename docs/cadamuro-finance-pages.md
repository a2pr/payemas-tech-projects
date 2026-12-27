# cadamuroxpayema hidden finance pages (rank 10, 5 h)

Notion: https://app.notion.com/p/441d92dfb6298182a621d9e3890e9711 (task "Hidden finance route" and "Finance pages that fetch from the new API" on the cadamuroxpayema upgrade page)
Repo: `/home/jarvis/Documents/Personal/cadamuroxpayema` (Vue 3 + vue-router + Bootstrap 5, Firebase Hosting, SPA rewrite `** → /index.html`)
Depends on: rank 5 (real routes in `src/router/index.ts`, invitation moved to `/wedding-dinner`) and rank 9 (Finance API: auth, endpoints, CORS).
Status: not started.

## Goal
- A private area on cadamuroxpayema.com.br that shows Cadamuro finance data from the rank 9 API. It has no public links and is not indexed.
- In scope: the route, the login screen, a small API client, the finance views and noindex. Out of scope: the API, auth logic, data model (rank 9), and route/sitemap/robots work for the public pages (rank 5).

## How it connects
"Hidden" only keeps the page out of search results. It is not security. The route path ships inside the JS bundle, so anyone who reads it can find the page. Every secret lives in the API. The SPA holds a token only after a login the API accepted.

```
 Browser (cadamuroxpayema.com.br)                         Finance API (rank 9)
 ┌──────────────────────────────────────────┐            ┌─────────────────────────┐
 │ /<secret>/login   LoginView.vue          │  POST      │ /auth/login             │
 │   password ─────────────────────────────────────────▶ │  checks secret,         │
 │   token ◀────────────────────────────────────────────  │  rate limit, returns    │
 │   saved in sessionStorage                │            │  short-lived token      │
 │                                          │            │                         │
 │ /<secret>/*  (meta.requiresAuth)         │  GET +     │ /finance/...            │
 │   router.beforeEach: no token → login    │  Bearer    │  CORS locked to the     │
 │   views → src/finance/api.ts ───────────────────────▶ │  Cadamuro origin        │
 │   401 → clear token → login              │ ◀───────── │                         │
 └──────────────────────────────────────────┘   JSON     └─────────────────────────┘
 Firebase Hosting: firebase.json header X-Robots-Tag: noindex on /<secret>/**
 The finance chunk is lazy-loaded, so the invitation page never downloads it.
```

Flows:
- **Login:** the user types the password, the API returns a token, the app saves it in sessionStorage and redirects to the dashboard.
- **Visit without a token:** the guard redirects to `/<secret>/login`. No data request goes out.
- **Expired or bad token:** the API returns 401. `api.ts` clears the token and redirects to login.
- **Crawler:** it gets the `X-Robots-Tag: noindex` header plus the meta tag. The path never appears in the sitemap, in robots.txt (listing it there would advertise it) or in any link.

## Phase 0: Decide (Human, 15 min)
Why Human: these are product and privacy calls only the owner can make.
- [x] Views (decided 2026-12-27), both read-only: **Monthly summary** and **Transaction search**.
- [ ] The secret path name (not `/finance`).
- [ ] Confirm the rank 9 contract: login endpoint, token type and lifetime, endpoint list and response shapes.

## Phase 1: Route shell (AI, 1 h)
Why AI: mechanical router and config work in a known codebase.
- [ ] In `src/router/index.ts` (built by rank 5), add a lazy `/<secret>` parent with `login` and the view children, `meta: { requiresAuth: true }` on everything except login, and one `beforeEach` guard.
- [ ] Noindex: in `firebase.json`, add a `headers` entry with `X-Robots-Tag: noindex, nofollow` for `/<secret>/**`. Also set `<meta name="robots" content="noindex">` from route meta for crawlers that render JS.
- [ ] Check that rank 5's sitemap/robots doesn't list the path.

## Phase 2: Login + API client (AI, 1 h)
Why AI: small and well specified once Phase 0 fixes the contract.
- [ ] `src/finance/api.ts`: one `fetch` wrapper. It reads the base URL from `VITE_FINANCE_API_URL` (`.env.prod` for `build:prod`), adds the Bearer token, and on 401 clears the token and redirects. No new dependency.
- [ ] `LoginView.vue`: a Bootstrap form with pt-BR text, showing the error states (wrong password, rate limited, API down).

## Phase 3: Finance views (AI, 2 h)
Why AI: UI built to the Phase 0 list. The Human reviews it on a phone.
- [ ] **Monthly summary:** a month picker, cards for income, expenses and balance from `GET /summary?month=`, and the month's transactions from `GET /transactions`.
- [ ] **Transaction search:** date range, category and text filters on `GET /transactions`, shown as a table. The text filter runs in the browser over the result.
- [ ] Mobile first, Bootstrap tables/cards, pt-BR text.
- [ ] Format BRL with the existing `formatCurrency` in `src/config/invitation.ts`. Export it or move it to `src/utils`, so the code isn't duplicated.
- [ ] Loading, empty and error states on every view.

## Phase 4: Verify + ship (AI verifies 30 min, Human ships 30 min)
Why split: the repo's CLAUDE.md lets only humans commit, push and run firebase commands.
- [ ] AI: `npm run build:prod` passes the type-check. Using playwright-cli (the repo's rule), check that an incognito visit to a view redirects to login, that a wrong password shows the error, that a valid login loads data, and that a forced 401 logs out. Check that the main chunk has no finance code (only the lazy chunk does).
- [ ] AI: record the results in the repo's `design/finance-pages-<date>.md` (the repo's plan convention).
- [ ] Human: set `VITE_FINANCE_API_URL`, commit, `firebase deploy`, and check the live header with `curl -I https://cadamuroxpayema.com.br/<secret>/login`.
- [ ] Human: fill in the Results on the Notion page.

## Estimate
5 h holds if rank 9 delivers a fixed contract. Both views are read-only. Write forms (add/edit an expense) add about 2 h. If the auth model changes (for example, Firebase Auth instead of a password + token), redo Phase 2.
