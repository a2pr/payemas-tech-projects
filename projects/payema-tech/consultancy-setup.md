# Consultancy setup (PRIORITY rank 3)

Weeks 1–3 (2026-12-28 to 2027-01-15, target close moved from 2027-01-10 on 2026-12-31). Budget 11 h. Setup = "ready to sell": steps 1, 2, 4 and 5 of `consultancy-agency.md`. Everything that runs after setup (weekly outreach, LGPD before week 3, GBP growth, first-client items) is rank 4: `consultancy-operations.md`.
What the products, prices, workflow and lead channels are: `projects/payema-tech/consultancy-agency.md`. This file only covers order, owners and how the pieces connect.
Notion: https://app.notion.com/p/43bd92dfb62980cd9ef6cbc1e94fb74c

## Close list (decided 2026-12-31)

Rank 3 closes when all of these are done. If the accountant's review is late, rank 3 stays open and nothing waits on it: rank 4 starts 2027-01-04 anyway, and a lead who accepts early gets the draft contract marked "em revisão".

- [x] **Contract/scope, proposal, onboarding + handover checklists** drafted (AI) and reviewed (Human), done 2027-01-01: `client-checklists.md` approved, `contract-template.md` v2.1 approved and frozen for the legal review. See Phase 3
- [ ] **Professional contract review:** v2 (external review applied 2027-01-01) sent with the accountant brief on 2027-01-04; setup closes on the accountant's review. The lawyer review of the template moved to rank 4, before the first paid client (decided 2027-01-01)
- [ ] **Accountant brief sent** (`accountant-brief.md`, 2027-01-04). Filling in the answers is rank 4. Add one question to the email: how long to keep client contracts (draft: contract length + 5 years) and fiscal records (`lgpd-papers.md` §2 row 3, decided 2027-01-02)
- [x] **Audit test:** `/audit-pass` on 2 real leads, then time the manual check-in (target about 8 min) (AI, then Human, 2027-01-02/03). 2027-01-01: ATIVIDA checked in 15 min (first run, new check 5a social links, 2f desktop view, Pass 2 to-do list on the lead page); Escola DOM 8 min (check 8 fixed: an old post not linked from the home page no longer counts). Done 2027-01-01
- [x] **Message templates** rewritten in your voice (Human), done 2027-01-02
- [x] **WhatsApp Business** texts pasted: catalogue, greeting, away message, quick replies (Human), done 2027-01-02. Categories: Software, Site, Agencia de consultoria
- [x] Hosting comparison: closed here, moved to rank 22 (`hosting-comparison.md`, by 2027-04-15, before the HostGator renewal on 2027-05-02). Prices assume Firebase (static) + HostGator Baby (PHP) until then
- [x] Lead volume: closed, replaced by the segment decision (dance + pilates/yoga first, health from month 2) and the 20 loaded leads. Recounting is rank 4's weekly outreach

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
                                        +--> Phase 5 tracker --> rank 4 operations (2 h/week)
```

- **Final prices** feed the offer, the proposal template and the WhatsApp catalogue. Nothing customer-facing is written with prices before Phase 1 ends.
- **The audit checklist** is the outreach hook: every first message carries its 3 findings. Rank 8 (free site audit tool) later automates this same checklist, so keep it as a plain list of checks with pass/fail rules.
- **Name + CNPJ** block the Pix key, the Google Business Profile, the WhatsApp profile and the contract's party block. Decide them first.
- **The outreach tracker** (Notion database, stages from the client workflow) is where rank 4's 2 h/week goes.
- **The one-page offer copy** gets reused by rank 6 (company site). That's a task on the company site's Notion page, not here.

## Pre-outreach review (before 2027-01-04)

The AI drafted these on 2026-12-30. Check each one before the first message goes out.

- [x] **PageSpeed API key** (2026-12-31): `PAGE_SPEED_INSIGHT_API_KEY` in the repo-root `.env`, restricted to PageSpeed Insights API; `audit_pass.py` reads it (tested on wedance.live: 96)
- [x] **Audit checklist** (`audit-checklist.md`): split into an AI pass (`/audit-pass` skill, writes to the Outreach tracker, Audit field + Check-in view) and a manual check-in. Rules decided in the 2026-12-30 grill session (see the file's Decided section). Have the AI run it on 2 real sites, then time your manual check-in (target about 8 min). Check the pass/fail rules and read the 3-findings PT text
- [x] **LGPD cold outreach** (`lgpd-cold-outreach.md`): risk accepted, opt-out line approved, rules in the workflow (2026-12-30)
- [x] **Message templates** (`message-templates.md`), rewritten 2027-01-02: open questions decided in the 2026-12-30 grill session; rewrite them in your own voice, check the follow-up timing and the segment variants (OAB/CFM)
- [x] **One-page offer review** (`one-page-offer.md`): decided in the 2026-12-30 grill session
- [x] **WhatsApp business number**: +55 41 99536-1821 (https://wa.me/5541995361821), filled into the offer, templates and WhatsApp Business profile (2026-12-30)
- [x] **Re-run Lighthouse on wedance.live** just before publishing the offer (AI). 2026-12-31: local Lighthouse 99/100/100/100 (perf 89, 99, 100 over 3 runs); PageSpeed Insights 96/100/100/100 twice, so the offer says "96 a 100"
- [x] **Publish the one-page offer as a public Notion page** (Human): published 2026-12-31, noindex: https://chivalrous-snap-8d7.notion.site/Payema-Tech-Sites-para-pequenos-neg-cios-de-Curitiba-447d92dfb62981d6b2ffee5b7079b4ba. GBP and WhatsApp site fields set
- [x] **WhatsApp Business** (`whatsapp-business.md`): paste the texts into the app, check the character limits and the catalogue prices. Open questions decided in the 2026-12-30 grill session (see the file's Decided section)
  - [x] Categories picked in the app (2026-12-30)
  - [x] Description pasted into the app (2026-12-30)
  - [x] Site: public offer link added 2026-12-31, later the company site
  - [x] Catalogue, greeting, away message, quick replies (2027-01-02)
- ~~Answer the "Open questions for Andres" at the bottom of each file~~ Only `lgpd-cold-outreach.md` has open ones left: moved to rank 4 (2026-12-31)
- ~~LGPD before cold outreach (before 2027-01-18)~~ Moved to rank 4, `consultancy-operations.md` (2026-12-31). Done here: data-request channel (Gmail until `/privacidade`, then contato@payemastech.com.br) and 6-month retention (2026-12-30)

## Phase 0: decisions (week 1, 0.5 h) — done 2026-12-28 except the accountant brief

| Task | Owner | Why |
|---|---|---|
| ~~CNPJ, referral fee, name, languages~~ Done 2026-12-28: the existing Simples Nacional CNPJ, 10% one-off referral fee, **Payemas Tech**, PT at launch (EN/ES on demand). See Decisions in the project file | Human | Done. |
| Send `accountant-brief.md` to the accountant with the contract draft (2027-01-04; the accountant is back that day). Filling in the answers (effective rate, nota fiscal per product) is rank 4 | Human | Replaces the 30% tax assumption. |

## Phase 1: investigation and prices (week 1, 4 h)

| Task | Owner | Why |
|---|---|---|
| ~~Competitor prices: 5+ Curitiba agencies/freelancers (sites, Workana/99Freelas) for sites, care plans, local SEO, in a table~~ Done 2026-12-29: Curitiba + São Paulo + California in `competitor-prices-2026-12-29.md` | AI | Web research and tabulation. |
| ~~Hosting comparison~~ Moved to rank 22 (`hosting-comparison.md`, by 2027-04-15), decided 2026-12-31. Client apps drafted in `infrastructure-proposal.pdf` (Firebase + Laravel on HostGator Baby). registro.br `.com.br`: R$40/year | AI | Public pricing pages. |
| ~~LGPD rules for B2B cold contact and the wording for the first message~~ Done 2026-12-30: `lgpd-cold-outreach.md` | AI drafts, Human checks | AI summarises the sources. You accept the risk. |
| ~~Lead volume on Google Maps~~ Closed 2026-12-31: replaced by the segment decision and the 20 loaded leads; recounting is part of rank 4 | Human (AI can help through the browser) | Maps is slow to scrape, and you judge what a "weak site" is faster by eye. |
| ~~Set final prices from the table~~ Done 2026-12-29: care plan R$450, half-price site setup with a 6-month care plan, minimum terms, 12-for-11 prepay, SEO técnico Básico R$500 / Completo R$800, monthly local SEO dropped. See Products in the project file | Human | Pricing is a business call. |

CNPJ open data, networking dates, SEO directories and the sample-site stack are left out. Outreach doesn't need them yet. Do them from the outreach hours or before rank 6.

## Phase 2: offer and audit checklist (week 1, 2 h)

| Task | Owner | Why |
|---|---|---|
| 15-minute audit checklist (PageSpeed mobile, mobile view, SSL/headers, broken links, GBP state, backups) with a pass/fail rule per check and a 3-findings output. Drafted; test on 2 real sites still open | AI drafts, Human tests on 2 real sites | AI writes it from `projects/focandonopositivo/seo-audit-2026-12-26.md`. Timing it on real sites shows whether it fits in 15 minutes. |
| ~~One-page offer in Portuguese (public Notion page)~~ Done 2026-12-31: published, see Pre-outreach review | AI drafts, Human edits and publishes | AI writes the copy. The tone and the publishing are yours. |

## Phase 3: contract and templates (week 2, 3 h)

| Task | Owner | Why |
|---|---|---|
| Contract/scope template (PT): scope, out of scope, timeline, Pix 50/50 over R$1.000 and 70/30 up to R$1.000, cancellation (incl. the rest of the site price due if a half-price setup client leaves before 6 months; 3/6-month minimum terms), 2 rounds of changes, material deadline (7 days, reminders 7/14/21, close at day 30), source code delivery, access check before payment with the 60% refund on failed recovery, data access and backups, 7-day handover, LGPD | AI drafted 2027-01-01 (`contract-template.md`), Human reviews, accountant reviews, decided 2026-12-31; v2 with the external review 2027-01-01, lawyer before the first paid client (rank 4) | AI does the drafting. Legal sign-off has to come from a person. `~/Documents/Msg/msg-notes/Consultancy Service Agreement Contract - Andres.pdf` is a UK contract where you were the consultant, so only its IP and confidentiality clauses are worth borrowing. |
| ~~Proposal template, onboarding and handover checklists~~ Done 2027-01-01: `client-checklists.md`, approved by Andres | AI drafted, Human reviewed | Already specified in the project file's workflow table. |
| Message templates: first WhatsApp/email with 3 findings, 2 follow-ups, call script, 90-day check-in. Drafted; rewrite open | AI drafts, Human edits | Has to sound like you. |
| ~~Onboarding form~~ Moved to rank 4, first-client section (2026-12-31) | AI drafts, Human reviews | Only used after a client signs. |
| ~~Privacy policy + cookie notice template (PT) for client sites~~ Moved to rank 4, first-client section (2026-12-31) | AI drafts | Only used after a client signs. |
| ~~Google Business Profile verification guide (PDF + video)~~ Moved to rank 4, first-client section (2026-12-31) | Human video, AI PDF | Needed by the first product 5 client. |

## Phase 4: channels and payments (week 2, 2 h of work + waiting)

| Task | Owner | Why |
|---|---|---|
| ~~Google Business Profile for the agency~~ Done 2026-12-31: verified, service area Curitiba, website = offer page. Services, photos and reviews are rank 4 (`gbp.md`) | Human | Needs your Google account and verification, which can take days. |
| ~~WhatsApp Business: profile, catalogue (final prices), greeting, quick replies from Phase 3.~~ All done 2027-01-02 | Human (AI writes the texts) | Runs on your phone. |
| ~~Pix key on the CNPJ~~ Done 2026-12-30: `39890150000153` (39.890.150/0001-53). Monthly billing reminder moved to rank 4, first-client section | Human | Bank access. |

Hosting setup (step 5 in the project file) moved to rank 4's first-client section. Provider picks stand until rank 22.

## Phase 5: tracker (week 2)

| Task | Owner | Why |
|---|---|---|
| ~~Outreach tracker database in Notion: workflow stages as statuses, plus the fields from the project file~~ Done 2026-12-28: https://app.notion.com/p/444d92dfb62981e4b80ec906bffc30b8 | AI (after you approve the Notion write) | Mechanical schema work. |
| ~~Load the first leads~~ Done: first batch of 20 (12 dance, 5 pilates/yoga, 3 law firms) | Human, or AI from your Maps list | Comes out of the lead-volume search. |
| ~~Weekly outreach~~ Moved to rank 4 (2026-12-31) | Human | Runs after setup. |

## Not in this 11 h

- Step 3 of the project file (focandonopositivo case study + product 1 sample site). For the first outreach, the fnp before/after numbers in the offer page are enough. Outreach can lead with product 2 (audit + fixes), which needs no sample site. The case study write-up is about 1–2 h and the sample site about 4–6 h. Stays a task on rank 6 (decided 2026-12-31).

## Decided (grill session 2026-12-31, setup split)
1. Contract/scope, proposal and onboarding/handover checklists stay in setup.
2. Onboarding form and the client-site privacy + cookie template move to rank 4 (first client).
3. Accountant brief: setup needs it sent; the answers move to rank 4.
4. The audit test (2 leads + timed check-in) is required to close.
5. The message template rewrite is required to close.
6. Hosting comparison becomes rank 22, by 2027-04-15 (first set to 2027-06-30, moved the same day to land before the HostGator Baby renewal on 2027-05-02).
7. Lead volume closes as replaced by the segments and the loaded batch.
8. Follow-up work is one project, rank 4 "Consultancy operations", with sections.
9. The contract needs a professional review before setup closes.
10. Rank 4 runs to 2027-02-26; hosting setup, Pix billing reminder, GBP verification guide and the accountant's answers move there.
11. The 2 open LGPD questions go to rank 4; step 3 stays on rank 6.
12. Reviewer: the accountant first, a lawyer only if flagged. Changed 2027-01-01 (contract v2): one lawyer review of the template before the first paid client, in rank 4; setup closes on the accountant's review.
13. If the review is late, rank 3 stays open and rank 4 starts 2027-01-04 anyway.
14. Dates: drafts 2027-01-01, your review 01-02/03, brief + contract sent 01-04 (the accountant is back that day), target close 2027-01-15.

## Decided (2027-01-01, brand name)
1. One name everywhere: **Payemas Tech**, the registered nome fantasia (CNPJ 39.890.150/0001-53). "Payema Tech" is retired on public profiles. Domain and email follow: `payemastech.com.br`, `contato@payemastech.com.br` (`payemastech.com` later). Both domains free on 2027-01-01 (RDAP 404). Profile changes: `consultancy-operations.md` → Profile rename.
