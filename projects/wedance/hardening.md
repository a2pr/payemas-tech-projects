# wedance.live hardening (round 2)

Notion: https://app.notion.com/p/443d92dfb62981088200e0d3ec954689
Repo: `~/Documents/Personal/wedance` (github.com/a2pr/wedance), Firebase project `wedance-fd9d4`
Rank 20 in `docs/PRIORITY.md`, after the 2027-02-26 window. About 13 h. Nothing blocks it.
Source: `wedance/designs/todo.txt` and the open findings in `wedance/designs/2026-12-27-tech-review.md`. Follows `upgrade.md` (closed 2026-12-27).

## Goal
- Every push and PR runs type-check, lint, unit tests, build and e2e on GitHub Actions.
- An e2e suite covers the whole flow: home, archived pages, old `/blo` seller links (prefill kept), `/programacao`, and the catch-all.
- Vue sits on stable 3.5.x with no `overrides`, and `npm audit --omit=dev` is clean.
- CSP, HSTS, nosniff, Referrer-Policy and Permissions-Policy are enforced on Firebase.
- Link previews (WhatsApp, Instagram) show per-page title, description and URL.
- Bootstrap CSS is trimmed and the Day page images go through imagetools.
- Styling pass on the home page.
- Lighthouse on prod stays at 100 on `/`, and the archived pages keep 99+ Perf.
- Out of scope: new event or lottery features, TypeScript/vitest majors unless CI makes them trivial.

## How it connects
```
 push / PR ──► .github/workflows/ci.yml (wedance repo)
                 ├─ type-check · eslint · oxlint · vitest --run · build
                 └─ e2e: vite preview + Playwright  (e2e/*.spec.ts)
                 └─ on failure ──► a2pr/payemas-tech-projects/.github/actions/discord-alert@main ──► #alerts
                                    (shared interface, see projects/alerting.md)

 Human: npm run build:prod && firebase deploy --only hosting   (deploy stays manual)
                 │
                 ▼
 Firebase Hosting ── firebase.json headers (CSP Report-Only 1 week ──► enforce)
                 ├─ prerendered per-route HTML (own og:* tags) ──► WhatsApp / Instagram previews
                 └─ rewrite ** → index.html ──► vue-router (unchanged)
```

- **Tests first.** CI and e2e land before the Vue pin and dep bumps, so the upgrades run against a guard instead of a manual click-through.
- **`vite preview` doesn't apply `firebase.json`.** E2E on preview checks the router redirects only. The 301s and headers stay a `curl` smoke test against prod (same as `upgrade.md` Phase 4).
- **Prerender changes what Firebase serves.** Each route gets its own `dist/<path>/index.html`. The catch-all rewrite must still send unknown paths to `/`. The e2e and the prod smoke test both cover it.
- **CSP and gtag.** The inline gtag bootstrap needs a hash. Moving it to `public/gtag-init.js` makes `script-src` hash-free, so later edits to `index.html` don't break the CSP.
- **Repo rules** (`wedance/.claude/CLAUDE.md`): AI needs approval before changing code. Design notes go in `wedance/designs/*.md`. Only the Human commits, pushes and deploys. New strings go in `src/constants/*`. Browser checks use playwright-cli.

## Phase 0: Decisions (30 min)
| Task | Owner | Why |
|---|---|---|
| Define "more styling": which sections, references in `designs/references/` | Human | Product decision. Phase 5 can't start without it |
| Pick the prerender approach: `vite-ssg` or a small post-build script that writes the 5 routes | Human | Adds a dependency or a build step. AI writes the trade-off in Phase 4's design note first if wanted |
| Add `DISCORD_WEBHOOK_URL` as a repo secret on a2pr/wedance | Human | Secrets are human-only |

## Phase 1: Safety net, CI and e2e (3 h)
| Task | Owner | Why |
|---|---|---|
| Design note `designs/<date>-ci-and-e2e.md`: jobs, e2e scenarios, what preview can't test | AI | Repo rule: design before code |
| `test:unit:run` script (`vitest run`), `.github/workflows/ci.yml` on push + PR: type-check, lint (no `--fix` in CI), unit, build, failure step with the shared discord-alert action | AI | The unit specs exist (16) but nothing runs them automatically |
| Playwright e2e in `e2e/`: home renders, `/blo?seller=samara&ticket=2` lands on sales with prefill, `/programacao` → events, `/nope` → `/`, archive banner links back home. Add as a CI job | AI | "Automated tests for whole flow". The seller links are the main traffic |
| Approve the design note, review the diff, push a branch and see CI go green and red once | Human | Repo rule. Proves the alert path |

## Phase 2: Dependencies (2 h)
| Task | Owner | Why |
|---|---|---|
| Pin `vue` to `~3.5.48`, delete the 13 `overrides`, `npm audit fix` (non-force) | AI | High severity: an rc runtime in prod and non-reproducible installs. Clears all 4 audit highs |
| Minor/patch bumps in range (`vue-router` 5.7, `vite`, `eslint`, `bootstrap` 5.3.9, …) and `oxlint` + `eslint-plugin-oxlint` together | AI | Low risk once CI is green |
| List the majors (TS 7, vitest 5, jsdom 31) as Notion tasks, don't do them here | AI | Kept out of scope on purpose |
| Review, run the app once by hand | Human | Repo rule |

## Phase 3: Security headers (1 h + 1 week wait)
| Task | Owner | Why |
|---|---|---|
| Move the gtag bootstrap to `public/gtag-init.js` | AI | Hash-free CSP |
| `firebase.json`: CSP as `Content-Security-Policy-Report-Only` plus HSTS (no `preload`), nosniff, Referrer-Policy, Permissions-Policy. Block is in the tech review | AI | Medium finding. Report-Only first, so nothing breaks |
| Deploy, then check DevTools console on `/` and an archived page for CSP reports during the week | Human | Deploys are human-only |
| Switch to the enforcing header, deploy, `curl -sI` check | AI + Human | AI edits and runs curl, Human deploys |

## Phase 4: Previews and performance (5.5 h)
| Task | Owner | Why |
|---|---|---|
| Prerender the routes with per-page `og:*`, `description` and `og:url` (approach from Phase 0). Keep the `noindex` on archived ones | AI | Link-preview bots don't run JS, so every URL previews as "Wedance" today |
| Trim Bootstrap: import only the used parts (or drop unused components). Measure CSS before/after | AI | 231 KB CSS, about 29 KiB unused, render-blocking for about 300 ms |
| Day page images (`schedule-side-*.png`, `welcome-flyer*.jpeg`, about 1.6 MB) through vite-imagetools, `srcset`, lazy below the fold | AI | Same pattern as the lottery and home images |
| Check WhatsApp previews of `/` and `/archived/2026/lottery` on a phone | Human | Needs a real phone |

## Phase 5: Styling (2 h, scope from Phase 0)
| Task | Owner | Why |
|---|---|---|
| Implement the styling changes, strings in constants, keep a11y at 100 | AI | Mechanical once the design is set |
| Review on phone and desktop | Human | Taste call |

## Phase 6: Ship (30 min)
| Task | Owner | Why |
|---|---|---|
| `npm run build:prod`, `firebase deploy --only hosting` | Human | Repo rule |
| Prod smoke: 301s keep the query, headers present, unknown path → `/`, Lighthouse phone + desktop on `/` and `/archived/2026/lottery` | AI | Same checks as `upgrade.md` plus headers |
| Fill Notion Results, close the page | Human | |

## Results
- Live URL:
- Lighthouse (before → after):
- CI link:
- Notes:
