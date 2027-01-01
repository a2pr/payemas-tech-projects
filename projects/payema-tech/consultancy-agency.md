# Consultancy agency for local businesses

Notion: https://app.notion.com/p/43bd92dfb62980cd9ef6cbc1e94fb74c

## Definition (2026-12-26)
- **Goal:** **R$6,000/month after tax**, so about **R$8,570/month in revenue** (updated 2026-12-29; it started as the US$1,000 target at about R$5.70 per dollar). Prices, contracts and invoices are in BRL.
- **Time:** 15 h/week, about 65 h/month. Move to 20 h/week (about 87 h/month) once paid client work is above 10 h/week for two weeks in a row.
- **Scope:** Curitiba, Paraná. In-person visits are possible, which helps close deals locally.
- **Also:** a test bed for the other projects (audit tool, booking app, lead API, alerting).

## Products (prices final 2026-12-29, see Costs and labour and `competitor-prices-2026-12-29.md`)

| # | Product | Type | Price (BRL) | Best for |
|---|---|---|---|---|
| 1 | Small-business site | One-off | R$1,200 (one page) / R$1,800 (up to 5 pages); half price upfront with a 6-month care plan | Businesses with only Instagram or WhatsApp |
| 2 | Site audit + fixes | One-off | (fix hours + 2 h) × R$100, minimum R$1,500 | Businesses with a slow, broken or old site |
| 3 | Hosting | Monthly | from R$60/month (static), from R$100/month (PHP), no minimum term | Every site we build or take over |
| 4 | Care plan (includes hosting) | Monthly | R$450/month, 3-month minimum | Every client after delivery |
| 5 | SEO técnico local (add-on) | One-off | Básico R$500 / Completo R$800 | Clients who want to show up on Google searches and Maps |
| 6 | Booking + WhatsApp reminders | Monthly | later | After the booking app exists (PRIORITY rank 17) |
| 7 | Event page (tickets by Pix, WhatsApp receipt, schedule) | One-off per event | to decide (draft R$600–900) | Studios with a festival, show, workshop or raffle. Plan: `event-sites.md` (PRIORITY rank 21) |

### 1. Small-business site (new)
For businesses that only exist on Instagram or WhatsApp and can't be found on Google.
- **What it is:** a 1–5 page site in Portuguese, built for phones first: home, services and prices, about, location/contact. A one-page version is the entry option.
- **Included:**
  - WhatsApp button and click-to-chat links on every page
  - Link to the Instagram profile and a highlight of recent posts (embed, or a static grid so the page stays fast)
  - Google Maps embed, hours, address, phone
  - Basic on-page SEO: titles, meta, `LocalBusiness` schema, sitemap, Search Console set up
  - Google Business Profile created or cleaned up and linked to the site
  - A `.com.br` domain registered in the client's name (registro.br)
  - Lighthouse 90+ on mobile, which also becomes a case-study number
- **Not included:** online shop, blog writing, logo/branding, photos (offered separately or by a partner).
- **Delivery:** 1–2 weeks. One page: about 8 h, R$1,200. Up to 5 pages: about 15 h, R$1,800. Built static (fast, cheap to host, little maintenance), so it fits the hosting product.
- **Half-price setup:** R$600 (one page) / R$900 (up to 5 pages) upfront when the client signs the care plan for 6 months. If they cancel before 6 months from go-live, a pro rata part of the rest is due: 1/6 per full month short (contract 8.2, v2.1 2027-01-01). Our answer to site subscriptions such as Synex (R$319–549/month, nothing upfront); no subscription at launch. Not offered on product 2.
- **Pitch:** "Your Instagram works for people who already follow you. This makes you show up when someone in Curitiba searches Google for what you do."
- **Deliverables:** the 1–5 page site with text written by us from the questionnaire; WhatsApp, Instagram and Maps; on-page SEO + Search Console; Google Business Profile linked; `.com.br` domain in the client's name; privacy policy + cookie notice page (template); Lighthouse 90+ on mobile; training video; before/after numbers. **Source code by Google Drive** once fully paid (half-price setup: after the 6 months, or after paying the rest of the site price).
- **From the client:** the onboarding form (text questionnaire, CNPJ/CPF for the domain, contacts, lawyer or council advisor if any); logo and photos (otherwise up to 5 free stock photos); access to Instagram and Google; text approval before going live.

### 2. Site audit + fixes
For businesses that already have a site.
- **Audit (the first part, also the sales tool):** speed (PageSpeed/Lighthouse mobile), SEO basics, mobile layout, SSL and security headers, broken links, Google Business Profile, backups. A report in plain Portuguese: 3–5 priorities, what each costs the business.
- **Fixes:** an agreed scope from the report (images, caching, metadata, plugins, updates, backups), with before/after numbers.
- **Delivery:** about 1 week, 8–15 h. Quoted from the audit: (fix hours + 2 h) × R$100, minimum R$1,500. The focandonopositivo work is the example.
- **Leads to:** hosting + care plan, or a rebuild as product 1 if the site isn't worth fixing.
- **Deliverables:** before the sale, the free quick audit (3 findings, no formal report). After signing: the full report (3–5 priorities, plain Portuguese, business impact), the agreed fixes, a privacy policy page if missing, a before/after report, and the recommendation (care plan or rebuild). No paid standalone audit at launch. The quote comes from the quick audit plus about 30 min of extra analysis.
- **From the client:** **access confirmed before any payment**: our own admin user on WordPress, hosting and domain. We check it free within 1 business day. If it fails: a separate access recovery at R$100/h (1–2 h), paid upfront. If that also fails, 60% of it is refunded and we offer a rebuild (product 1).

### 3. Hosting
- **What it is:** the client's site hosted by us, so updates, backups and fixes don't depend on a third party.
- **Two setups:**
  - Static sites (product 1): Cloudflare Pages / Netlify or similar. Very low cost, so the price is mostly the service.
  - WordPress / PHP sites (product 2): shared hosting or a small VPS for several clients. Cost per client goes down as more clients join.
- **Included:** SSL, monthly backups (reuse `scripts/fnp-backup.sh`), uptime alerts (the alerting project, done: `projects/alerting.md`), DNS management. The domain stays in the client's name.
- **Labour:** 30 min/month (updates, backup check, alerts). No site changes; those are billed at R$100/h or come with the care plan.
- **Sold:** on its own (static sites from R$60/month, PHP/WordPress from R$100/month, because PHP sites share the HostGator plan) or included in the care plan.
- **Deliverables:** hosting with SSL and DNS, monthly backups, uptime alerts, monthly updates. Moving an existing site in: included in product 1, part of the quote in product 2, R$100/h (1 h minimum) for hosting-only clients.
- **From the client:** technical-contact access on registro.br; monthly Pix in advance.

### 4. Care plan
- **R$450/month**, one plan (no tiers; standalone hosting is the cheaper option). Add a higher tier once 2+ clients regularly go over 2 h.
- Hosting (product 3) plus: monthly updates, backup check, uptime alerts, a short monthly report (visits, speed, anything fixed, and a technical SEO line: Search Console errors, indexing, mobile speed; small fixes come out of the 2 h). At most **2 h/month** of labour: about 1.5 h of small changes (prices, hours, photos, text) and 30 min for updates, the backup check and the report.
- Hours that aren't used don't carry over. Extra time is billed at R$100/h in 30-minute blocks. Anything bigger is quoted separately.
- **Minimum term:** 3 months, then month to month. 6 months when it comes with the half-price site setup.
- **Annual prepay:** 12 months for the price of 11 by Pix, offered at delivery (not on the offer page). Also applies to hosting.
- This is the recurring income: every product 1 and 2 client is offered a care plan at delivery.
- **Deliverables:** everything in hosting; up to 2 h/month including updates, backup check and report (about 1.5 h left for changes), changes done within 2 business days; same-day response when the site goes down; report by WhatsApp by the 5th (visits, speed, Search Console errors and indexing, what was done); review every 3 months. **Source code by Google Drive** when the client leaves or on request (half-price setup: after the rest of the site price is paid).
- **From the client:** change requests by WhatsApp in business hours; monthly Pix in advance; the minimum term.

### 5. SEO técnico local (add-on)
Sold on top of product 1, 2 or 4, never on its own. One-off, technical only: no monthly plan and no marketing (no GBP posts, review replies or ranking tracking), decided 2026-12-29. Ongoing checks live in the care plan report.
- **Básico, R$500 (about 5 h incl. 2 h non-coding, floor R$344):** page titles and meta descriptions, `LocalBusiness` schema, sitemap + Search Console set up and indexing checked, the client's Google Business Profile claimed and linked to the site.
- **Completo, R$800 (about 8 h incl. 2 h, floor R$550):** Básico plus keyword research for the business type and neighbourhood (for example "dentista no Batel", "academia Água Verde"), page content for those searches, a full Google Business Profile (categories, services, photos), the same name, address and phone in the main Brazilian directories, a baseline ranking report at delivery.
- R$800 is the ceiling; drop items to quote lower, never below R$500.
- **Expectations:** results take 2–3 months. Never promise first place.
- **Deliverables:** the Básico or Completo items above, plus a guide (PDF + video) for Google Business Profile verification. The video is recorded while setting up the agency's own profile.
- **From the client:** official name, address and phone confirmed in the form; a Gmail account for the profile; **the verification step**, done by the client with our guide. If it's delayed, everything else is delivered and the profile part is finished once it comes through.

## Client terms (grill session 2026-12-29)
Apply to every product. They go into the onboarding form, the proposal and the contract.
- **Onboarding form:** one per client (Google Forms or Notion), with sections by product. It opens with our LGPD notice (what we collect, why, how long, deletion on request) and a consent checkbox. For the client's customers' data on the site we are the "operador" and the client the "controlador". Work starts once the form is complete.
- **Passwords never go in the form.** The client creates a user for us (WordPress admin, hosting sub-account, registro.br technical contact, Business Profile manager). If that isn't possible, they share through a one-time link (Bitwarden Send). Our access is removed when the work or contract ends.
- **Material deadline:** 7 days from kickoff. Reminders by WhatsApp and email on days 7, 14 and 21, each stating the deadline and what happens next. Day 30: formal closing notice and the project closes. Settlement as a cancellation (contract 10.1, v2 2027-01-01): before the first delivery for review we keep 30% of the total price and refund the rest of the upfront; after it, the upfront is kept.
- **Changes:** 2 rounds, each one consolidated list sent within 5 business days of the review. Only on work already done. New items or scope changes are quoted separately. Extra rounds are billed at R$100/h.
- **Legal:** the client approves all text before it goes live. If they have a lawyer or council advisor, that review happens inside round 1. If not, it's skipped. For regulated segments (CFM, OAB) we apply our own checklist, which isn't legal sign-off.
- **Support:** WhatsApp, Monday to Friday 9 to 18. Holidays: 8 to 12, urgent problems only (site down). Requests made on holidays count from the next business day. Clients get notice before our holidays.
- **Out of scope:** business email setup, professional photography, logo/branding, blog writing.

## Getting leads in Curitiba
Channels to test, roughly from cheapest to most effort:
- **Google Maps:** search "<business type> + <neighbourhood>" (Batel, Água Verde, Centro, Bigorrilho, Portão, Cabral, Juvevê). Listings with no website, few photos or old reviews are product 1 and 5 leads. Listings with a slow website are product 2 leads.
- **Instagram:** location tags and hashtags (#curitiba, #batelcuritiba, #<businesstype>curitiba). Businesses with a good following and no link in the bio (or only a WhatsApp/Linktree link) are product 1 leads.
- **New companies:** Receita Federal open CNPJ data (dados abertos) filtered by Curitiba and activity code (CNAE) for clinics, salons, gyms. New businesses need a site and haven't picked a supplier yet.
- **Referral partners:** accountants (contadores) who open MEIs and small companies, photographers, social media managers who don't build sites, and coworking spaces. Offer a referral fee (for example 10% of the first project).
- **Networking:** ACP (Associação Comercial do Paraná), Sebrae-PR events and courses, BNI or similar business groups in Curitiba, neighbourhood business associations.
- **Local groups:** Facebook and WhatsApp groups for Curitiba business owners and entrepreneurs (help first, sell second).
- **Walking around:** visit streets with many small businesses (for example Batel, Centro) with a printed one-page offer and a QR code to the sample audit.
- **Our own visibility:** Google Business Profile for the agency, the case studies, and later the free site audit tool (rank 8) as a lead magnet.
- **Rules:** contact businesses only with their public business details, say who we are and why we are writing, and stop if they ask (LGPD).

## Client workflow: from lead to long-term client
Each stage is a status in the outreach tracker (Notion database).

```mermaid
flowchart TD
    A["Lead found (Maps, Instagram, referral)"] --> B["Free quick audit: 3 findings, 15 min"]
    B --> C["First message with the 3 findings"]
    C -->|"no reply after 3 tries"| N["Nurture: check-in after 90 days"]
    C -->|reply| D["Call or visit: goals, budget, who decides"]
    D --> E{"Product 2: audit + fixes?"}
    E -->|no| P
    E -->|yes| F["Access check: client creates our user, free, 1 business day"]
    F -->|OK| P
    F -->|fails| G["Paid access recovery, R$100/h, 1-2 h"]
    G -->|OK| P
    G -->|fails| H["Refund 60%, offer a rebuild (product 1)"]
    H --> P
    P["Proposal within 48 h, valid 15 days"] -->|rejected or expired| L["Lost: note why, then nurture"]
    P -->|accepted| W["Contract + first Pix payment + nota fiscal"]
    W --> O["Onboarding form: LGPD consent, product sections, our users created"]
    O --> M{"Material in 7 days?"}
    M -->|"no: reminders on days 7, 14, 21"| X["Day 30: project closed, settled as a cancellation (keep 30% before the first delivery)"]
    M -->|yes| V["Delivery (product 2: full report first, then fixes)"]
    V --> R["Review: 2 rounds, legal review inside round 1"]
    R --> Y["Client approves the text, second Pix, goes live"]
    Y --> Z["Handover: training video, before/after numbers, Google review, code by Drive if fully paid"]
    Z --> Q["Recurring: hosting or care plan, report by the 5th"]
    Q --> T["Every 3 months: review, next step, ask for a referral"]
    T --> Q
    Q -->|client leaves| U["Handover within 7 days: files, domain, source code; our access removed"]
```

| Stage | What happens | Exit when | Time |
|---|---|---|---|
| 1. Lead | Business found and added to the tracker (source, type, neighbourhood, contact, which product fits). Contact = a channel the business published (Maps, its site, Instagram business bio), never CNPJ open data. No sensitive data | Quick audit done | — |
| 2. Qualified | 15-minute audit: 3 findings, product fit, price estimate | First message sent | 15 min |
| 3. Contacted | Cold lead: WhatsApp asking permission first (template A3), findings after a yes. Warm/referred: first message with the 3 findings. Every message says who we are and where we got the contact, and ends with the opt-out line. Follow-up after 3–4 days, then one last one after a week. "Parar" → confirm once, status "Não contatar" the same day | Reply, or 3 tries with no reply → Nurture | 1–2 weeks |
| 4. Conversation | Call or visit (15–30 min): their goals, budget, who decides, access to the current site/domain/Instagram | They want a proposal | 1 call |
| 5. Proposal | Proposal within 48 h: findings, product(s), price, timeline, valid for 15 days. Follow-up on day 3 and day 10 | Accepted → Won. Rejected or expired → Lost (write down why) | ≤15 days |
| 6. Won | Contract signed, first Pix paid (50%, or 70% up to R$1.000), nota fiscal issued | Payment received | 1–3 days |
| 7. Onboarding | Kickoff checklist: access (domain, hosting, Google, Instagram), logo, photos, texts, a WhatsApp group with the client | Everything received | ≤1 week |
| 8. Delivery | Build or fix, one review round with the client, final check (Lighthouse, mobile, links, forms) | Client approves | 1–2 weeks |
| 9. Handover | After approval: the rest by Pix (50%, or 30% up to R$1.000), nota fiscal, then go live the same day. Training video, before/after numbers. Ask for a Google review on the Payemas Tech Business Profile and permission to quote it and use the project as a case study. Fill in Hours on the tracker | Paid | 1 day |
| 10. Recurring client | Hosting / care plan starts. Monthly: Pix billing at the start of the month, updates, backup check, a short report | Ongoing | monthly |
| 11. Review and grow | Every 3 months: review the numbers, suggest the next step (SEO add-on, booking, new pages). Ask for a referral | Upsell, referral, or keep as is | quarterly |

- **Nurture:** leads with no reply and lost proposals get a check-in after 90 days with something new (a new finding, a case study). Unanswered leads are deleted after the retention period (6 months, decided 2026-12-30).
- **Não contatar:** anyone who opts out. Keep only business name, channel and date so they are never contacted again.
- **Leaving:** a client who leaves gets their files, domain and access handed over within 7 days (it's in the contract). It keeps the reputation clean and makes it easy for them to come back.
- **Numbers to track every month:** leads added, contacted, reply rate, proposals sent, won rate, revenue (one-off and monthly), hours, active care plans.

## Proof: what to collect from past projects
For each project (focandonopositivo, cadamuroxpayema, wedance, andrespayema.com):
- [ ] Before and after numbers: Lighthouse scores, load time, page weight (example: andrespayema.com images −82.6%, 4.08 MB → 0.71 MB)
- [ ] SEO results: indexed pages, Search Console coverage, titles and meta fixed
- [ ] Risks removed: backups automated, security headers, HTTPS/HSTS, updates turned back on
- [ ] Screenshots: before/after on mobile, the Lighthouse panel, the audit report
- [ ] What it means for the business: faster on phones, found on Google, less risk of losing data
- [ ] Time and effort it took (useful for pricing)
- [ ] A short quote from the site owner, if there is one
- [ ] Permission to show the site publicly
- Output: one-page case studies in Portuguese, plus a sample audit report to attach to outreach.

## Missing setup (notas fiscais already covered)
- [ ] **One-page offer** in Portuguese: problem, the products, prices or "a partir de", case study links, WhatsApp button. A public Notion page or a simple landing page; don't wait for the company site (rank 6).
- [ ] **Sample site** for product 1: a demo site for a made-up Curitiba business, to show leads what they would get.
- [ ] **WhatsApp Business**: business profile, catalogue with the products, quick replies, a greeting message.
- [ ] **Google Business Profile** for the agency (a service-area business in Curitiba): free, and local clients search here.
- [ ] **Contract / scope template** (Portuguese): scope, deliverables, what is out of scope, timeline, payment, cancellation, data access and backups, handover when a client leaves, LGPD clause.
- [ ] **Proposal template**: findings, product(s), price, timeline, valid for 15 days.
- [ ] **Onboarding checklist**: access, assets and texts to ask for.
- [ ] **Handover checklist**: final checks, training video, testimonial request.
- [x] **Payment terms** (decided 2026-12-26, updated 2026-12-28): **Pix only**. One-off jobs over R$1,000: 50% upfront, 50% on delivery. Jobs of R$1,000 or less: 70% at the start, 30% on delivery. Care plans and hosting paid monthly in advance. Minimum terms (2026-12-29): care plan 3 months, 6 months with the half-price site setup, hosting none. Annual prepay: 12 for 11.
- [ ] **Payments setup**: ~~Pix key in the business name (CNPJ)~~ Done 2026-12-30: Pix key is the CNPJ **39.890.150/0001-53** (`39890150000153`). Still open: monthly billing reminder for care plans.
- [ ] **Hosting setup**: pick providers (see investigation), a template for static sites, backup + alerting reused from the existing scripts.
- [ ] **Audit checklist**: a 15-minute manual audit (PageSpeed, mobile view, SSL, Google Business Profile, broken links) that gives 3 findings per lead. The audit tool (rank 8) automates this later.
- [x] **Outreach tracker** (done 2026-12-28, first 20 leads loaded): Notion database with the workflow stages as statuses, plus business, type, neighbourhood, source, contact, product fit, value, date, next step.
- [ ] **Message templates** (Portuguese): first WhatsApp/email with the 3 findings, follow-ups, a call script, the 90-day check-in.

## Investigation (before setting final prices)
- [x] **Competitor prices** (done 2026-12-29): Curitiba, São Paulo and California in `competitor-prices-2026-12-29.md`. Prices set from it (see Products).
- [ ] **Hosting:** compare static hosting (Cloudflare Pages, Netlify, Vercel) and shared hosting/VPS (HostGator, Hostinger, a small VPS) on cost, Brazil latency, backups and effort. Check the current registro.br price for `.com.br`.
  - Draft for client apps (Firebase + Laravel on HostGator Baby, Stage 2 after 10 clients): `infrastructure-proposal.pdf`. Fixed costs and labour: see Costs and labour.
- [ ] **Lead volume:** count, on Google Maps, businesses per type and neighbourhood with no site or a weak site, and pick the 1–2 types with the most.
- [ ] **CNPJ open data:** how to download and filter new companies by Curitiba + CNAE, and how often it is updated.
- [ ] **Networking:** dates and costs for ACP, Sebrae-PR and BNI events in Curitiba (Q1 2027).
- [ ] **LGPD for B2B outreach:** what is allowed for cold contact with business data, and what to put in the first message.
- [ ] **SEO add-on:** which Brazilian directories matter for local businesses, and a free tool for the one-off baseline ranking report.
- [ ] **Sample site stack:** the fastest way to build product 1 sites again and again (static template, maybe Astro or plain HTML/CSS).

## Costs and labour (grill session 2026-12-29)
### Fixed costs for 2027 (at R$5.70/USD)
| Item | Renews | Cost | Per month |
|---|---|---|---|
| HostGator Baby plan | 2027-05-02 | US$203.88 (R$1,162) | R$97 |
| Domain 1 | 2027-05-02 | US$22.99 (R$131) | R$11 |
| Domain 2 | 2027-06-24 | R$65 | R$5 |
| Domain 3 | 2027-08-04 | R$340.27 | R$28 |
| payemastech.com.br (registro.br, added 2026-12-30) | on registration | R$40 | R$3 |
| **Total** | | **R$1,738** | **R$145** |

- Domain 4 (R$65) renews 2028-08-03, so it isn't counted in 2027.
- May 2 is R$1,293 at once (76% of the year). Set aside about R$325/month from January to April.
- Only the Baby plan is shared by clients (PHP hosting). The domains are company overhead; client domains are in the client's name and the client pays registro.br directly.
- Domain 3 is expensive at R$340: check a registrar transfer before August.

### Labour
- **Floor:** R$68.75/h before tax (about R$48/h after the 30%). Used only to check that a price covers the work; clients never see an hourly rate.
- **Goal pace:** R$8,570/month in revenue needs about R$99 per hour worked at 20 h/week (R$132 at 15 h/week). Billing every hour at the floor tops out at about R$5,980 before tax, so most hours have to go to packages.
- **Non-coding work:** 2 h is added to each one-off package (products 1, 2 and 5) for the sales call, proposal, onboarding and the two Pix payments. Monthly plans get none.
- **Internal rate:** R$100/h for extra hours and audit fixes. Extra hours are billed in 30-minute blocks (R$50 minimum).
- **Check:** write down the real hours on the first 2–3 clients and adjust the hours below.

| Product | Hours | Floor | Price | Per hour worked |
|---|---|---|---|---|
| 1. Site, one page | 8 h + 2 h | R$688 | R$1,200 | R$120 |
| 1. Site, up to 5 pages | 15 h + 2 h | R$1,169 | R$1,800 | R$106 |
| 2. Audit + fixes | fix hours + 2 h | hours × R$68.75 | hours × R$100, minimum R$1,500 | R$100 |
| 3. Hosting, static | 30 min | R$34 | from R$60 | — |
| 3. Hosting, PHP | 30 min + Baby plan share | R$62 at 5 clients, R$173 at 1 | from R$100 | covers costs from 3 clients |
| 4. Care plan | at most 2 h | about R$165 | R$450 | R$225 |
| 5. SEO técnico, Básico | 3 h + 2 h | R$344 | R$500 | R$100 |
| 5. SEO técnico, Completo | 6 h + 2 h | R$550 | R$800 | R$100 |

Example at 20 h/week: 10 care plans at R$450 (20 h) plus 3 sites a month averaging R$1,800 (about 40 h) bring in R$9,900 using 60 of 87 hours. Getting to 10 care plans is the hard part, not the pricing.

## Plan
Tracked as PRIORITY rank 3 (steps 1, 2, 4, 5 = setup, `consultancy-setup.md`), rank 4 (steps 6–8 plus LGPD and first-client items, `consultancy-operations.md`) and rank 22 (hosting comparison, `hosting-comparison.md`). Split 2026-12-31.
1. **Investigation:** competitor prices, hosting, lead volume (about 4 h). Then set the final prices.
2. Write the one-page offer and the audit checklist (about 2 h).
3. Build 1 case study from focandonopositivo (its audit is already in `projects/focandonopositivo/seo-audit-2026-12-26.md`) and the product 1 sample site.
4. Contract, proposal, onboarding/handover checklists and message templates (about 3 h).
5. WhatsApp Business, Google Business Profile, Pix key, hosting setup (about 2 h).
6. Outreach tracker with the workflow stages. First batch of 20 Curitiba businesses loaded, add more as it runs out; audit and contact 8 a week (4 with a site, 4 without; cut from 10 on 2026-12-30). Contact 5 referral partners (accountants, photographers).
7. First client: run the full workflow, ask for a testimonial, start the care plan.
8. Every month, record the workflow numbers, revenue, hours and clients on the Notion page.

## Decisions (grill session 2026-12-28)
- **Company:** Payemas Tech, invoiced from the existing **Simples Nacional** CNPJ 39.890.150/0001-53 (not MEI). The CNPJ is also the Pix key.
- **Tax:** plan every price as **30% tax / 70% revenue** until the accountant confirms the real rate (`accountant-brief.md`).
- **Languages:** PT only at launch. EN/ES are added when a lead asks for them.
- **Goal:** 1 paying client in Q1 2027 (by 2027-03-31). Revenue goals get revisited later. Paid client work comes before every PRIORITY rank that isn't tied to a date.
- **Clients:** a mix of MEIs and larger small businesses, not mostly MEIs.
- **Entry product:** the **footprint site** (the one-page version of product 1), so the business can be found online. It comes with hosting (product 3) by default, and the care plan is offered as an upgrade. Businesses with a weak site get product 2 (audit + fixes).
- **Referral fee:** 10% of the first project, paid once after the client's last payment. No share of recurring revenue.
- **Contract review:** the scope depends on what the accountant offers. Their questions are in `accountant-brief.md`.
- **Proof:** show the focandonopositivo numbers without naming the site until the owner agrees.

### Segments
| Segment | Role | Product | Notes |
|---|---|---|---|
| Dance studios | **Main** | Footprint site (schedule, prices, trial-class WhatsApp) | wedance.live is the proof. Start with warm intros |
| Pilates / yoga / functional studios | **Main** | Same template as dance | |
| Health professionals | Second, from month 2 | Site + local SEO | The template needs the council fields (CFM Res. 2.336/23: name + CRM on every page). Check the CFO/CRP rules first |
| Lawyers | Secondary | Audit + fixes, or a new site. Cold approach + accountant referrals | OAB Prov. 205/2021: copy stays informative, no promised results. Check the rule on publishing fees |
| Beauty and aesthetics | Inbound only | Footprint site, no care-plan push | High volume, low budget |
| Accountants | Referral partners | — | 5 in month 1 |
| Food | Archived | — | iFood already covers what a site would do. Revisit if a GBP-only/menu product appears |

### Lead plan (outreach starts 2027-01-04)
1. Week of 2027-01-04: warm intros through the dance network, with wedance as proof.
2. From week 3: 10 cold WhatsApp messages a week to studios with no site or a weak one, asking permission first (template A3), the 3 findings after a yes. Only after the "LGPD before cold outreach" to-dos in `consultancy-setup.md` are done.
3. From week 4: in-person visits to the 3–5 best leads.
4. Month 1, in parallel: contact accountant partners.
5. First batch in the tracker: 20 leads (12 dance, 5 pilates/yoga, 3 law firms). Tracker and workflow: https://app.notion.com/p/444d92dfb62981e4b80ec906bffc30b8

## Open questions
- ~~Contract review: accountant only, or a lawyer too?~~ Decided 2027-01-01: the accountant on 2027-01-04, then one lawyer review of the template before the first paid client (rank 4).
- Food: which product, if any, fits them?
