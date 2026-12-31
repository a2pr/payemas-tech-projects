# Consultancy setup (PRIORITY rank 3)

Weeks 1–2 (2026-12-28 to 2027-01-10). Budget 11 h, then about 2 h/week of outreach until 2027-02-26.
What the products, prices, workflow and lead channels are: `projects/payema-tech/consultancy-agency.md`. This file only covers order, owners and how the pieces connect.
Notion: https://app.notion.com/p/43bd92dfb62980cd9ef6cbc1e94fb74c

## How it connects

```
Phase 0 decisions (name, CNPJ, languages)
   |                     \
   v                      v
Phase 1 investigation --> final prices --+--> Phase 2 one-page offer --+
   (competitors, hosting,                |                             |
    lead volume, LGPD)                   +--> Phase 3 proposal/contract|
                                                                       v
Phase 2 audit checklist ---> 3 findings per lead ---> Phase 3 message templates
                                                                       |
Phase 4 WhatsApp Business + GBP + Pix key  <-- needs name + CNPJ       |
                                       \                               v
                                        +--> Phase 5 tracker --> outreach (2 h/week)
```

- **Final prices** feed the offer, the proposal template and the WhatsApp catalogue. Nothing customer-facing is written with prices before Phase 1 ends.
- **The audit checklist** is the outreach hook: every first message carries its 3 findings. Rank 8 (free site audit tool) later automates this same checklist, so keep it as a plain list of checks with pass/fail rules.
- **Name + CNPJ** block the Pix key, the Google Business Profile, the WhatsApp profile and the contract's party block. Decide them first.
- **The outreach tracker** (Notion database, stages from the client workflow) is where the 2 h/week goes. It is step 6 of the project file, but outreach can't start without it, so it's pulled in here.
- **The one-page offer copy** gets reused by rank 6 (company site). That's a task on the company site's Notion page, not here.

## Pre-outreach review (before 2027-01-04)

The AI drafted these on 2026-12-30. Check each one before the first message goes out.

- [x] **PageSpeed API key** (2026-12-31): `PAGE_SPEED_INSIGHT_API_KEY` in the repo-root `.env`, restricted to PageSpeed Insights API; `audit_pass.py` reads it (tested on wedance.live: 96)
- [ ] **Audit checklist** (`audit-checklist.md`): now split into an AI pass (`/audit-pass` skill, writes to the Outreach tracker, Audit field + Check-in view) and a manual check-in. Rules decided in the 2026-12-30 grill session (see the file's Decided section). Create a free PageSpeed API key (`PSI_KEY`) for the AI pass. Have the AI run it on 2 real sites, then time your manual check-in (target about 8 min). Check the pass/fail rules and read the 3-findings PT text
- [x] **LGPD cold outreach** (`lgpd-cold-outreach.md`): risk accepted, opt-out line approved, rules in the workflow (2026-12-30)
- [ ] **Message templates** (`message-templates.md`): open questions decided in the 2026-12-30 grill session; rewrite them in your own voice, check the follow-up timing and the segment variants (OAB/CFM)
- [x] **One-page offer review** (`one-page-offer.md`): decided in the 2026-12-30 grill session
- [x] **WhatsApp business number**: +55 41 99536-1821 (https://wa.me/5541995361821), filled into the offer, templates and WhatsApp Business profile (2026-12-30)
- [x] **Re-run Lighthouse on wedance.live** just before publishing the offer (AI). 2026-12-31: local Lighthouse 99/100/100/100 (perf 89, 99, 100 over 3 runs); PageSpeed Insights 96/100/100/100 twice, so the offer says "96 a 100"
- [x] **Publish the one-page offer as a public Notion page** (Human): published 2026-12-31, noindex: https://chivalrous-snap-8d7.notion.site/Payema-Tech-Sites-para-pequenos-neg-cios-de-Curitiba-447d92dfb62981d6b2ffee5b7079b4ba. GBP and WhatsApp site fields set
- [ ] **WhatsApp Business** (`whatsapp-business.md`): paste the texts into the app, check the character limits and the catalogue prices. Open questions decided in the 2026-12-30 grill session (see the file's Decided section); categories are picked in the app, the site link waits for the published offer
  - [x] Categories picked in the app (2026-12-30)
  - [x] Description pasted into the app (2026-12-30)
  - [x] Site: public offer link added 2026-12-31, https://chivalrous-snap-8d7.notion.site/Payema-Tech-Sites-para-pequenos-neg-cios-de-Curitiba-447d92dfb62981d6b2ffee5b7079b4ba (Human), later the company site
- [ ] Answer the "Open questions for Andres" at the bottom of each file

### LGPD before cold outreach (before week 3, 2027-01-18)
- [ ] Balancing test, 1 page, simplified ANPD Annex II model (AI drafts, Human approves)
- [ ] Simplified record of processing, art. 37 (AI drafts, Human approves)
- [ ] Privacy notice text (AI drafts, Human approves). It is published on the company site (rank 6, `company-site.md`). Until then, cold outreach is WhatsApp only (A3 needs no link); emails wait for the page
- [x] Data-request channel: a2payema.work@gmail.com until `/privacidade` is live, then contato@payematech.com.br (decided 2026-12-30; domain and Zoho to-dos in `company-site.md`)
- [ ] "Não contatar" status in the Outreach tracker (AI)
- [x] Retention period: 6 months for unanswered leads (decided 2026-12-30)
- [ ] Deferred (end of the line, doesn't block outreach): accountant confirms the CNPJ is under the LC 123/2006 limit (small-agent rules); lawyer review of `lgpd-cold-outreach.md` (Human)

## Phase 0: decisions (week 1, 0.5 h) — done 2026-12-28 except the accountant brief

| Task | Owner | Why |
|---|---|---|
| ~~CNPJ, referral fee, name, languages~~ Done 2026-12-28: the existing Simples Nacional CNPJ, 10% one-off referral fee, **Payema Tech**, PT at launch (EN/ES on demand). See Decisions in the project file | Human | Done. |
| Send `accountant-brief.md` to the accountant and fill in the answers (effective rate, nota fiscal per product, contract review) | Human | Replaces the 30% tax assumption. |

## Phase 1: investigation and prices (week 1, 4 h)

| Task | Owner | Why |
|---|---|---|
| ~~Competitor prices: 5+ Curitiba agencies/freelancers (sites, Workana/99Freelas) for sites, care plans, local SEO, in a table~~ Done 2026-12-29: Curitiba + São Paulo + California in `competitor-prices-2026-12-29.md` | AI | Web research and tabulation. |
| Hosting comparison (Cloudflare Pages, Netlify, Vercel vs Hostinger/HostGator/small VPS). Client apps drafted in `infrastructure-proposal.pdf` (Firebase + Laravel on HostGator Baby). registro.br `.com.br` price found 2026-12-30: R$40/year | AI | Public pricing pages. |
| LGPD rules for B2B cold contact and the wording for the first message | AI drafts, Human checks | AI summarises the sources. You accept the risk. |
| Lead volume on Google Maps: count no-site or weak-site businesses for 3–4 types in 3–4 neighbourhoods, pick the best 1–2 types | Human (AI can help through the browser) | Maps is slow to scrape, and you judge what a "weak site" is faster by eye. |
| ~~Set final prices from the table~~ Done 2026-12-29: care plan R$450, half-price site setup with a 6-month care plan, minimum terms, 12-for-11 prepay, SEO técnico Básico R$500 / Completo R$800, monthly local SEO dropped. See Products in the project file | Human | Pricing is a business call. |

CNPJ open data, networking dates, SEO directories and the sample-site stack are left out. Outreach doesn't need them yet. Do them from the outreach hours or before rank 6.

## Phase 2: offer and audit checklist (week 1, 2 h)

| Task | Owner | Why |
|---|---|---|
| 15-minute audit checklist (PageSpeed mobile, mobile view, SSL/headers, broken links, GBP state, backups) with a pass/fail rule per check and a 3-findings output | AI drafts, Human tests on 2 real sites | AI writes it from `projects/focandonopositivo/seo-audit-2026-12-26.md`. Timing it on real sites shows whether it fits in 15 minutes. |
| One-page offer in Portuguese (public Notion page): problem, products, "a partir de" prices, WhatsApp button, the fnp numbers as proof | AI drafts, Human edits and publishes | AI writes the copy. The tone and the publishing are yours. |

## Phase 3: contract and templates (week 2, 3 h)

| Task | Owner | Why |
|---|---|---|
| Contract/scope template (PT): scope, out of scope, timeline, Pix 50/50 over R$1.000 and 70/30 up to R$1.000, cancellation (incl. the rest of the site price due if a half-price setup client leaves before 6 months; 3/6-month minimum terms), 2 rounds of changes, material deadline (7 days, reminders 7/14/21, close at day 30), source code delivery, access check before payment with the 60% refund on failed recovery, data access and backups, 7-day handover, LGPD | AI drafts, Human reviews. Whether an accountant or lawyer reviews it is still open (check-in later) | AI does the drafting. Legal sign-off has to come from a person. `~/Documents/Msg/msg-notes/Consultancy Service Agreement Contract - Andres.pdf` is a UK contract where you were the consultant, so only its IP and confidentiality clauses are worth borrowing. |
| Proposal template, onboarding and handover checklists | AI | Already specified in the project file's workflow table. |
| Message templates: first WhatsApp/email with 3 findings, 2 follow-ups, call script, 90-day check-in | AI drafts, Human edits | Has to sound like you. |
| Onboarding form (Google Forms or Notion): LGPD notice + consent, sections by product, no passwords. See Client terms in the project file | AI drafts, Human reviews | One standard list of what we need per product. |
| Privacy policy + cookie notice template (PT) for client sites | AI drafts, lawyer/accountant if available | Every product 1 site gets it; product 2 adds it if missing. |
| Google Business Profile verification guide (PDF + video) | Human records the video while setting up the agency profile (Phase 4), AI writes the PDF | Product 5 clients do the verification step themselves. |

## Phase 4: channels and payments (week 2, 2 h of work + waiting)

| Task | Owner | Why |
|---|---|---|
| ~~Google Business Profile for the agency~~ Done 2026-12-31: verified, service area Curitiba, website = offer page. Texts and open items (services, photos, reviews) in `gbp.md` | Human | Needs your Google account and verification, which can take days. |
| WhatsApp Business: profile, catalogue (final prices), greeting, quick replies from Phase 3 | Human (AI writes the texts) | Runs on your phone. |
| ~~Pix key on the CNPJ~~ Done 2026-12-30: `39890150000153` (39.890.150/0001-53). Monthly billing reminder for care plans (calendar event) still open | Human | Bank access. |

Hosting setup (step 5 in the project file) waits until the first client. Picking the provider in Phase 1 is enough until then.

## Phase 5: tracker and outreach (week 2, then 2 h/week)

| Task | Owner | Why |
|---|---|---|
| ~~Outreach tracker database in Notion: workflow stages as statuses, plus the fields from the project file~~ Done 2026-12-28: https://app.notion.com/p/444d92dfb62981e4b80ec906bffc30b8 | AI (after you approve the Notion write) | Mechanical schema work. |
| ~~Load the first leads~~ Done: first batch of 20 (12 dance, 5 pilates/yoga, 3 law firms). Add more as the batch runs out (8 a week) | Human, or AI from your Maps list | Comes out of the lead-volume search. |
| Weekly: 8 leads (4 AI audits via `/audit-pass` + 4 no-site), 8 contacts, follow-ups, 5 referral partners in the first month | Human | Sending messages and talking to clients is your job. AI can pre-fill audit findings into the tracker. |

## Not in this 11 h

- Step 3 of the project file (focandonopositivo case study + product 1 sample site). For the first outreach, the fnp before/after numbers in the offer page are enough. Outreach can lead with product 2 (audit + fixes), which needs no sample site. The case study write-up is about 1–2 h and the sample site about 4–6 h. Do them from the buffer, or as part of rank 6.
