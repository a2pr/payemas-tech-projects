# Company site (payemastech.com)

Notion: https://app.notion.com/p/43fd92dfb629812d9481c58aa482fd44
Rank: 6 in `docs/PRIORITY.md`. Weeks 3–4 (2027-01-11 to 2027-01-22). Estimate: about 12–13 h (was 10 h; PT/EN/ES adds 2–3 h).
Status: not started. No repo yet (checked `~/Documents` on 2026-12-27).

## Goal
- A public site in Portuguese, English and Spanish (decided 2026-12-27) that explains the offer in `projects/payema-tech/consultancy-agency.md`, shows proof, and captures leads in Curitiba.
- Reuse the andrespayema.com pipeline (`~/Documents/Personal/portafoliov3`): prerendered React + Vite, Vitest suites, `Seo.tsx`, sitemap/robots, CI.
- First case studies: the focandonopositivo backup and the SEO audit.
- The contact page defines the lead interface that rank 7 (serverless lead API) implements.
- Out of scope: blog, the audit tool (rank 8), the product 1 sample site (rank 3 step 3), linking from andrespayema.com (goes on the round 2 Notion page).

## How it connects

```
  projects/payema-tech/consultancy-agency.md ──(offer, prices, products)──┐
  projects/focandonopositivo/{seo-audit-*,upgrade}.md ─────────┤ copy
  projects/alerting.md ───────────(backup is watched)─────────┤
                                                              ▼
  portafoliov3 (template) ──copy once──▶  payemastech repo (new)
                                          /  /servicos  /casos/focandonopositivo  /contato  /404
                                          prerender → static HTML → host from rank 3
                                                              │
                                    /contato form             │
                                          │ POST /leads (contract below)
                                          ▼
                       rank 7 Lead API ──▶ lead store ──▶ outreach tracker (Notion, rank 3)
                                          │
                       until rank 7 ships: WhatsApp link + mailto, no form POST
                                          │
                       rank 8 audit tool reuses the same POST /leads (source="audit-tool")
```

Flows:
1. **Visitor → lead (now):** Contato shows the WhatsApp click-to-chat button (https://wa.me/5541995361821, +55 41 99536-1821) and email. No backend.
2. **Visitor → lead (after rank 7):** the form posts JSON to `VITE_LEAD_API_URL`. If the variable is unset at build time, the form is not rendered and flow 1 is used. Switching is one env var plus a rebuild.
3. **Deploy:** push to `main` → CI runs tests and build → upload to the host chosen in rank 3 (SSH like portafoliov3 if HostGator, git-connected if Cloudflare Pages/Netlify). A failed deploy posts to Discord through `.github/actions/discord-alert` from `projects/alerting.md`.

## Lead interface (rank 7 implements it)

`POST {VITE_LEAD_API_URL}/leads`, `Content-Type: application/json`, CORS allowed for the site origin only.

| Field | Type | Rule |
|---|---|---|
| `name` | string | required, 2–100 chars |
| `email` | string | required if `whatsapp` empty, valid email |
| `whatsapp` | string | required if `email` empty, digits only after trim, 10–13 digits (BR with or without 55) |
| `business` | string | optional, ≤100 |
| `website` | string | optional, valid URL |
| `message` | string | required, 10–2000 chars |
| `product` | enum | optional: `site`, `audit`, `hosting`, `care`, `seo`, `other` |
| `source` | string | required: `site-contact` (rank 8 sends `audit-tool`) |
| `consent` | boolean | required, must be `true` (LGPD checkbox: "Aceito ser contatado sobre este pedido") |
| `company` | string | honeypot, hidden input; non-empty → API returns 201 and drops it |

Responses: `201 {"id": "..."}` · `400 {"errors": {"field": "reason"}}` · `429` rate limited · `5xx` → the form shows the WhatsApp link.
The site validates the same rules in the browser for UX only. The API is the trust boundary and re-validates everything. Rate limiting and storage are rank 7's job.

## Phases

### Phase 0: inputs (before week 3)
| Task | Owner | Why |
|---|---|---|
| Final prices, agency name, offer text (rank 3 steps 1–2) | Human | Business decisions. The site only publishes them. |
| Pick the host (rank 3 hosting investigation) | Human | Payment and account. |
| Register `payemastech.com.br` at registro.br (R$40/year, CNPJ), DNS on registro.br's free DNS (Modo Avançado, up to 40 records). `payemastech.com` at Stage 2 or later. Both were free on 2027-01-01 (RDAP 404) | Human | Decided 2026-12-30. registro.br over GoDaddy: GoDaddy renews `.com.br` at about US$30/year. Blocks the agency email, `/privacidade` and E1. |
| Check Zoho Mail Forever Free (signup from Brazil, app), then create `contato@payemastech.com.br`. Fallback: HostGator Baby email if it accepts the domain | Human | Free: 5 users, 1 domain, web/app only (no IMAP). Agency email for E1, the WhatsApp profile, the offer page and data requests. |
| DNS records for Zoho: MX, SPF, DKIM, DMARC | AI writes, Human enters | Cold emails from a new domain land in spam without them. |
| Switch the email on the WhatsApp profile and the offer page from a2payema.work@gmail.com to contato@payemastech.com.br when `/privacidade` is live | Human | Gmail is the interim address (decided 2026-12-30). |
| Ask the focandonopositivo owner for permission to show the site, plus a short quote | Human | Consultancy proof checklist requires it, and it is a relationship. |

### Phase 1: repo from the template (1.5 h)
| Task | Owner | Why |
|---|---|---|
| New repo: copy portafoliov3, delete `legacy/`, `issues/`, About/Portfolio pages and their data/tests; keep `Seo.tsx`, `entry-server.tsx`, `prerender.ts`, `smoke.sh`, routes/seo/a11y/hydration tests | AI | Mechanical; the pipeline already works. |
| `lang="pt-BR"`, new routes list, sitemap/robots/llms.txt for the new paths | AI | Mechanical, tests cover the drift. |
| Create the GitHub repo | Human | Account access. |

### Phase 2: pages (3.5 h)
| Task | Owner | Why |
|---|---|---|
| Home: problem, the 5 products as cards, one case study teaser, WhatsApp CTA | AI draft | Text comes from `consultancy-agency.md`. |
| Serviços: one section per product with "a partir de R$…", included / not included | AI draft | Same source. |
| `ProfessionalService` JSON-LD (Curitiba, service area, WhatsApp), OG image | AI | Same pattern as portafoliov3 `Seo.tsx`. |
| Review the Portuguese copy and tone | Human | Native-level copy is what sells; AI drafts, Human signs off. |
| EN and ES versions: path prefixes `/en/…` and `/es/…` (PT at the root), one strings file per language, `hreflang` links in `Seo.tsx`, every language in the sitemap, and a language switch in the header (2–3 h) | AI translates and wires it up, Human checks the ES and EN | Prerendering gives one static page per language, so no i18n library is needed. |
| Mobile check and Lighthouse 90+ mobile on every page | AI | The site is itself proof of product 1. |
| Proposal pages: `/proposta/<random code>` per client, not linked from anywhere, noindex and out of the sitemap, print stylesheet so the browser's "Salvar como PDF" gives a clean PDF. Replaces the Notion proposal pages (decided 2027-01-01, `client-checklists.md`) | AI | A random code because the page shows the client's prices; a sequential path could be guessed. |

### Phase 3: case study (2 h)
| Task | Owner | Why |
|---|---|---|
| `/casos/focandonopositivo`: audit (59/100 baseline, 3 top risks in plain terms) and backup (monthly, verified, 7.2 MB gz in 119 s, Discord alert on failure, tested Drive-down fallback) | AI draft | All numbers are already in this repo. |
| Frame it honestly: fixes are scheduled (ranks 13–16), so it shows audit + risk removed, no before/after scores yet | AI | No invented results. Add after-numbers when ranks 14–16 close. |
| Screenshots (Lighthouse panel, audit summary), owner quote | Human | Needs the owner and a real browser. |

### Phase 4: contact page (1.5 h)
| Task | Owner | Why |
|---|---|---|
| Contato: WhatsApp button, email, hours/area; form behind `VITE_LEAD_API_URL` with the fields above, client-side validation, honeypot, LGPD checkbox, privacy note | AI | Spec is fixed above. |
| `/privacidade`: Payemas Tech privacy notice (outreach + site form): who we are, data kept, legítimo interesse, 6-month retention, opt-out and data-request email. Text: `lgpd-papers.md` §3 (drafted 2027-01-02) | AI | Cold outreach emails link here (`lgpd-cold-outreach.md`, decided 2026-12-30). |
| Cookie banner + Google Analytics 4: GA4 loads only after "Aceitar"; "Aceitar" and "Recusar" with equal weight; "Preferências de cookies" link in the footer reopens it. Pick the GA4 retention (2 or 14 months) and fill it into `lgpd-papers.md` §2 row 6. Build it reusable: it is the client-site cookie template (decided 2027-01-02, `lgpd-papers.md`) | AI, Human creates the GA4 property | Analytics cookies need consent before they load (LGPD art. 7 I). |
| Tests: form hidden when the env var is unset; payload shape matches the contract; error → WhatsApp fallback shown | AI | One check that fails if the contract drifts. |

### Phase 5: deploy (1.5 h)
| Task | Owner | Why |
|---|---|---|
| CI: test + build + deploy for the chosen host, failure → `discord-alert` action | AI | Reuses portafoliov3 `ci.yml` and the alerting action. |
| DNS, host secrets (`SSH_*` or host token), `DISCORD_WEBHOOK_URL` | Human | Credentials. |
| Search Console, submit sitemap, link from the agency Google Business Profile | Human | Google account. |
| Replace the Notion offer page (https://app.notion.com/p/447d92dfb62981d6b2ffee5b7079b4ba) with one line: "Nosso site agora é payemastech.com.br" + link. Don't delete it; old GBP/WhatsApp/message links point there. Swap the GBP and WhatsApp site fields to the new site | Human | Decided 2026-12-31 (`one-page-offer.md`). |
| Fill the Notion Results: live URL, Lighthouse score | Human | Notion edits are the Human's. |

### Later (rank 7, not counted in the 10 h)
- Set `VITE_LEAD_API_URL` in CI and rebuild. This closes the Notion task "Connect contact form to the lead API".

## Cross-repo tasks (put on their Notion pages, not here)
- Lead API (https://app.notion.com/p/43fd92dfb629816db62afe94e8a50c3e): "Implement `POST /leads` per the contract in `projects/payema-tech/company-site.md`; allow CORS for the site origin."
- andrespayema.com round 2 (https://app.notion.com/p/442d92dfb6298178abfec2ac5b28e796): "Link FreelanceCta to the company site."

## Open questions
- Host: decided by the rank 3 investigation. If it picks Cloudflare Pages/Netlify, the SSH deploy steps are dropped.
- Does the focandonopositivo owner allow naming the site? If not, publish it as "portal de notícias em Curitiba" with no URL.
- Add andrespayema.com (images −82.6%) as a second, smaller case study? It is our own site, so it is weaker proof. Default: no.
