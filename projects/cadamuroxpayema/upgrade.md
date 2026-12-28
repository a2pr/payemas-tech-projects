# cadamuroxpayema.com.br upgrade: /wedding-dinner move and tech review

Notion: https://app.notion.com/p/441d92dfb6298182a621d9e3890e9711
Repo: `~/Documents/Personal/cadamuroxpayema` (github.com/a2pr/cadamuroxpayema)
Rank 5 in `docs/PRIORITY.md`, about 3 h, weeks 2–3. Starts after rank 4 (wedance upgrade).
Status: **closed 2026-12-28.** Deployed (commits `13bf42e`, `ed2de9a`) and verified on prod. Results and findings: repo `design/routes-upgrade-2026-12-28.md` and Notion "Results". Still for the human: real-phone + WhatsApp preview check.

## Goal
- The 2026-09-04 invitation moves off `/` to `/wedding-dinner`. `/` gets a small new home page.
- Real routes in place, so ranks 9–10 (finance API, hidden finance pages) only add a route and a guard.
- The tech review leaves behind patched deps, lint and one test, a Lighthouse number, and a list of findings in Notion "Results".
- In scope: the Notion tasks "real routes", "move to /wedding-dinner", "decide what / shows", "robots/meta", "tech review".
- Out of scope: the Notion tasks "hidden finance route" and "finance pages". Those are rank 10, and they need rank 9's API. Hiding a route is not security, so the real auth lives in the API (rank 9).

## How everything connects

```
 Browser ──▶ Firebase Hosting (project "cadamuroxpayema", public: dist/)
               rewrite "**" → /index.html   (already there, so deep links work)
                         │
                   index.html  (static <head>: robots noindex, OG tags)
                         │
                   main.ts → App.vue = <RouterView/>      ← today App.vue IS the invitation
                         │
              src/router/index.ts                          ← today routes: []
   ┌─────────────────┼──────────────────────┬──────────────────────────────┐
   /                 /wedding-dinner        /:pathMatch(.*)* → /         (rank 10 later)
   HomeView.vue      WeddingDinnerView.vue                                /<secret path>
   (new, small)      (current App.vue body,                               FinanceView + beforeEach
                      config/invitation.ts                                guard, calls rank 9 API
                      and components unchanged)                           with a token
```

- **Today:** `App.vue` renders the invitation directly. `routes` is empty and there is no `<RouterView>`. Firebase already rewrites every path to `index.html`, so no hosting change is needed for new routes. The Notion task "add the host rewrite" is already done.
- **After:** the invitation markup moves as-is into `src/views/WeddingDinnerView.vue`, and `App.vue` becomes `<RouterView/>`. Views are lazy-loaded the way wedance does it (`component: () => import(...)`), and a catch-all redirects to `/`.
- **Link to rank 4:** wedance archives its old routes under `/archived/2026`. Pick one convention for both sites before starting (see open questions). The Notion page says `/wedding-dinner`.
- **Link to ranks 9–10:** rank 10 adds one route with `meta: { requiresAuth: true }`, a `router.beforeEach` guard and a view that calls the API. This plan adds nothing for that yet, because a placeholder route would ship a public, empty page.
- **SEO/meta:** this is a SPA with no prerender, so WhatsApp/OG crawlers only ever see `index.html`'s `<head>`. Per-route OG tags would need prerendering, so skip them. The `<head>` tags become generic (site name, not the dinner), and `document.title` gets set per route in `router.afterEach`. `robots: noindex, nofollow` stays global: the site is private, and the finance pages must stay out of search. That makes a sitemap pointless, so skip it. `robots.txt` gets `Disallow: /` to match.
- **Lint/tests:** wedance already has eslint + oxlint + vitest on the same stack (Vue 3.5, vue-router 5, Vite 8, TS 6). Copy its config files rather than building new ones.

## Tech review findings so far (2026-12-27)
| Area | Finding | Action |
|---|---|---|
| Stack | Vue 3.5.41, vue-router 5.2.0, Vite 8.2.1, Bootstrap 5.3.8, TS 6.0.3, vue-tsc 3.3.9. Engines `^22.18 \|\| >=24.12`, local Node 22.22.2 | Fine. Stay on TS 6 (7.x is a major bump, so it waits) |
| Security | `npm audit --omit=dev`: 4 vulns (vite **critical**, vue, @vue/server-renderer, source-map-js high). Full tree: 12 (3 critical). All have fixes | `npm update` within the current ranges (vite 8.4.6, vue 3.5.48, vue-router 5.7.7) and re-run the audit |
| Lint/tests | None. Only prettier | Copy the wedance eslint/oxlint/vitest setup. One router test: `/wedding-dinner` renders, an unknown path redirects to `/` |
| CI/deploy | No `.github/`. Deploy is a manual `firebase deploy` by the Human (repo CLAUDE.md: the AI never runs firebase commands) | Leave it manual. Hooking the deploy into `projects/alerting.md` goes on the Notion page as a later task, not in this plan |
| Perf | Bootstrap JS bundle imported globally in `main.ts`. Google Fonts loaded on every page | Check whether any component needs `bootstrap.bundle` JS. If none does, drop the import. Measure Lighthouse before and after |
| Repo hygiene | Untracked `skills-lock.json`, an empty committed `.env`, a `refences/` typo dir, the default Vite README | List them in the findings. Fix only if it takes minutes |

## Phases

**AI**: code, config and text that can be reviewed as a diff. **Human**: git commits/push, `firebase deploy`, checks on a real phone, and decisions about content. The repo's CLAUDE.md says only humans commit, push and deploy.

### Phase 0: decisions (Human, 10 min)
| Task | Owner | Why |
|---|---|---|
| ~~Pick the path~~ Decided 2026-12-27: `/wedding-dinner` | Human | Done |
| ~~What `/` shows~~ Decided 2026-12-27: an "under construction" page (pt-BR), about 30 min, inside the 3 h | Human | Done |

### Phase 1: routes and move (AI, about 1 h)
| Task | Owner | Why |
|---|---|---|
| Write the design note in the repo's `design/routes-upgrade-2026-12-XX.md` (repo rule: plans go there, in English, with the result appended) | AI | Text. Follows the repo's own convention |
| Move the `App.vue` body to `src/views/WeddingDinnerView.vue`. `App.vue` → `<RouterView/>` | AI | A mechanical move, checked by the build |
| Fill `routes` (`/`, the dinner path, catch-all). Lazy imports. `afterEach` sets `document.title` | AI | Code |
| Add `HomeView.vue`: a simple "em construção" page. User-facing text in pt-BR | AI | Code |
| Make the `<head>` generic. Point `canonical`/`og:url` at the root. Add `public/robots.txt` (`Disallow: /`) | AI | Static text |
| `npm run build` + `vue-tsc` pass. Check `/`, the dinner path and a bad path with `vite preview` + playwright-cli at mobile width | AI | Verifiable locally. The repo rule says playwright-cli for the browser |

### Phase 2: tech review (AI, about 1 h)
| Task | Owner | Why |
|---|---|---|
| `npm update` within the ranges, `npm audit` back to 0 prod vulns, build still passes | AI | Local and reversible |
| Copy the wedance eslint/oxlint/vitest config + deps. Add `lint` and `test:unit` scripts. Add one router test | AI | Reuses a setup that already works |
| Check the `bootstrap.bundle` JS usage. Drop it if unused | AI | Code |
| Lighthouse mobile on `vite preview`, before and after | AI | A number for Notion "Results" |
| Write the findings table into the design note | AI | Text |

### Phase 3: ship (Human, about 30 min)
| Task | Owner | Why |
|---|---|---|
| Review the diff, commit and push | Human | Repo rule |
| `npm run build:prod` + `firebase deploy` | Human | Repo rule. Needs the Firebase login |
| Open `/`, the dinner path, and a bad path on a phone. Paste the link into WhatsApp to check the preview | Human | Real device, real share preview |
| Fill Notion "Results" (live URL, Lighthouse, findings) and tick the tasks | Human | Notion is the record, and this plan doesn't edit it |

## Done when
- `/wedding-dinner` shows the invitation exactly as before. `/` shows the "under construction" page. Unknown paths go to `/`.
- `npm audit --omit=dev` shows 0. `npm run lint`, `npm run test:unit` and `npm run build` pass.
- Lighthouse mobile score and findings are recorded in Notion.

## For the Notion page (not this plan)
- Rank 10: hidden finance route = route + `meta.requiresAuth` + `beforeEach` guard + token from rank 9's API. Keep `noindex`.
- Later: deploy via GitHub Actions + the alerting action from `projects/alerting.md`.
