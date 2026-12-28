# Consultancy agency for local businesses

Notion: https://app.notion.com/p/43bd92dfb62980cd9ef6cbc1e94fb74c

## Definition (2026-12-26)
- **Goal:** about **R$5,700/month** (the US$1,000 target at about R$5.70 per dollar, PTAX December 2026). Plan around **R$6,000**. Prices, contracts and invoices are in BRL.
- **Time:** 15 h/week, about 60 h/month.
- **Scope:** Curitiba, Paraná. In-person visits are possible, which helps close deals locally.
- **Also:** a test bed for the other projects (audit tool, booking app, lead API, alerting).

## Products (draft prices, all to be checked in the investigation below)

| # | Product | Type | Price (BRL) | Best for |
|---|---|---|---|---|
| 1 | Small-business site | One-off | R$1,200–2,500 | Businesses with only Instagram or WhatsApp |
| 2 | Site audit + fixes | One-off | R$1,500–2,500 | Businesses with a slow, broken or old site |
| 3 | Hosting | Monthly | R$60–120/month | Every site we build or take over |
| 4 | Care plan (includes hosting) | Monthly | R$350–600/month | Every client after delivery |
| 5 | Local SEO (add-on) | One-off + monthly | R$600–1,000 setup, R$300–500/month | Clients who want to show up on Google searches and Maps |
| 6 | Booking + WhatsApp reminders | Monthly | later | After the booking app exists (PRIORITY rank 17) |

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
- **Delivery:** 1–2 weeks, about 8–15 h. Built static (fast, cheap to host, little maintenance), so it fits the hosting product.
- **Pitch:** "Your Instagram works for people who already follow you. This makes you show up when someone in Curitiba searches Google for what you do."

### 2. Site audit + fixes
For businesses that already have a site.
- **Audit (the first part, also the sales tool):** speed (PageSpeed/Lighthouse mobile), SEO basics, mobile layout, SSL and security headers, broken links, Google Business Profile, backups. A report in plain Portuguese: 3–5 priorities, what each costs the business.
- **Fixes:** an agreed scope from the report (images, caching, metadata, plugins, updates, backups), with before/after numbers.
- **Delivery:** about 1 week, 8–15 h. The focandonopositivo work is the example.
- **Leads to:** hosting + care plan, or a rebuild as product 1 if the site isn't worth fixing.

### 3. Hosting
- **What it is:** the client's site hosted by us, so updates, backups and fixes don't depend on a third party.
- **Two setups:**
  - Static sites (product 1): Cloudflare Pages / Netlify or similar. Very low cost, so the price is mostly the service.
  - WordPress / PHP sites (product 2): shared hosting or a small VPS for several clients. Cost per client goes down as more clients join.
- **Included:** SSL, monthly backups (reuse `scripts/fnp-backup.sh`), uptime alerts (the alerting project, done: `projects/alerting.md`), DNS management. The domain stays in the client's name.
- **Sold:** on its own (R$60–120/month) or included in the care plan.

### 4. Care plan
- Hosting (product 3) plus: monthly updates, backup check, uptime alerts, 1–2 h of small changes (prices, hours, photos, text), a short monthly report (visits, speed, anything fixed).
- Hours that aren't used don't carry over. Anything bigger is quoted separately.
- This is the recurring income: every product 1 and 2 client is offered a care plan at delivery.

### 5. Local SEO (add-on)
Sold on top of product 1, 2 or 4, never on its own.
- **Setup (one-off):** keyword research for the business type and neighbourhood (for example "dentista no Batel", "academia Água Verde"), page titles and content for those searches, `LocalBusiness` schema, a full Google Business Profile (categories, services, photos, posts), listings in Brazilian directories with the same name, address and phone everywhere, a plan for getting reviews.
- **Monthly:** 2–4 Google Business Profile posts, reply suggestions for reviews, one content update, a report on rankings for 5–10 searches and on Maps views/calls.
- **Expectations:** results take 2–3 months. Never promise first place.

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

| Stage | What happens | Exit when | Time |
|---|---|---|---|
| 1. Lead | Business found and added to the tracker (source, type, neighbourhood, contact, which product fits) | Quick audit done | — |
| 2. Qualified | 15-minute audit: 3 findings, product fit, price estimate | First message sent | 15 min |
| 3. Contacted | First message (WhatsApp/email/in person) with the 3 findings. Follow-up after 3–4 days, then one last one after a week | Reply, or 3 tries with no reply → Nurture | 1–2 weeks |
| 4. Conversation | Call or visit (15–30 min): their goals, budget, who decides, access to the current site/domain/Instagram | They want a proposal | 1 call |
| 5. Proposal | Proposal within 48 h: findings, product(s), price, timeline, valid for 15 days. Follow-up on day 3 and day 10 | Accepted → Won. Rejected or expired → Lost (write down why) | ≤15 days |
| 6. Won | Contract signed, 50% Pix paid, nota fiscal issued | Payment received | 1–3 days |
| 7. Onboarding | Kickoff checklist: access (domain, hosting, Google, Instagram), logo, photos, texts, a WhatsApp group with the client | Everything received | ≤1 week |
| 8. Delivery | Build or fix, one review round with the client, final check (Lighthouse, mobile, links, forms) | Client approves | 1–2 weeks |
| 9. Handover | Go live, the other 50% by Pix, nota fiscal, short training video, before/after numbers. Ask for a testimonial and permission to use it as a case study | Paid | 1 day |
| 10. Recurring client | Hosting / care plan starts. Monthly: Pix billing at the start of the month, updates, backup check, a short report | Ongoing | monthly |
| 11. Review and grow | Every 3 months: review the numbers, suggest the next step (SEO add-on, booking, new pages). Ask for a referral | Upsell, referral, or keep as is | quarterly |

- **Nurture:** leads with no reply and lost proposals get a check-in after 90 days with something new (a new finding, a case study).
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
- [x] **Payment terms** (decided 2026-12-26, updated 2026-12-28): **Pix only**. One-off jobs over R$1,000: 50% upfront, 50% on delivery. Jobs of R$1,000 or less: 70% at the start, 30% on delivery. Care plans and hosting paid monthly in advance.
- [ ] **Payments setup**: Pix key in the business name (CNPJ), monthly billing reminder for care plans.
- [ ] **Hosting setup**: pick providers (see investigation), a template for static sites, backup + alerting reused from the existing scripts.
- [ ] **Audit checklist**: a 15-minute manual audit (PageSpeed, mobile view, SSL, Google Business Profile, broken links) that gives 3 findings per lead. The audit tool (rank 8) automates this later.
- [ ] **Outreach tracker**: Notion database with the workflow stages as statuses, plus business, type, neighbourhood, source, contact, product fit, value, date, next step.
- [ ] **Message templates** (Portuguese): first WhatsApp/email with the 3 findings, follow-ups, a call script, the 90-day check-in.

## Investigation (before setting final prices)
- [ ] **Competitor prices in Curitiba:** at least 5 agencies or freelancers for small-business sites, care plans and local SEO (their sites, Workana/99Freelas, Google Maps).
- [ ] **Hosting:** compare static hosting (Cloudflare Pages, Netlify, Vercel) and shared hosting/VPS (HostGator, Hostinger, a small VPS) on cost, Brazil latency, backups and effort. Check the current registro.br price for `.com.br`.
- [ ] **Lead volume:** count, on Google Maps, businesses per type and neighbourhood with no site or a weak site, and pick the 1–2 types with the most.
- [ ] **CNPJ open data:** how to download and filter new companies by Curitiba + CNAE, and how often it is updated.
- [ ] **Networking:** dates and costs for ACP, Sebrae-PR and BNI events in Curitiba (Q1 2027).
- [ ] **LGPD for B2B outreach:** what is allowed for cold contact with business data, and what to put in the first message.
- [ ] **SEO add-on:** which Brazilian directories matter for local businesses, and which tool to use for tracking rankings (free options first).
- [ ] **Sample site stack:** the fastest way to build product 1 sites again and again (static template, maybe Astro or plain HTML/CSS).

## Plan
1. **Investigation:** competitor prices, hosting, lead volume (about 4 h). Then set the final prices.
2. Write the one-page offer and the audit checklist (about 2 h).
3. Build 1 case study from focandonopositivo (its audit is already in `projects/focandonopositivo/seo-audit-2026-12-26.md`) and the product 1 sample site.
4. Contract, proposal, onboarding/handover checklists and message templates (about 3 h).
5. WhatsApp Business, Google Business Profile, Pix key, hosting setup (about 2 h).
6. Outreach tracker with the workflow stages. Add 30 Curitiba businesses, audit 10 of them, contact 10 a week. Contact 5 referral partners (accountants, photographers).
7. First client: run the full workflow, ask for a testimonial, start the care plan.
8. Every month, record the workflow numbers, revenue, hours and clients on the Notion page.

## Decisions (grill session 2026-12-28)
- **Company:** Payema Tech, invoiced from the existing **Simples Nacional** CNPJ (not MEI).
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
2. From week 3: 10 cold WhatsApp messages a week to studios with no site or a weak one, each carrying 3 findings.
3. From week 4: in-person visits to the 3–5 best leads.
4. Month 1, in parallel: contact accountant partners.
5. First batch in the tracker: 20 leads (12 dance, 5 pilates/yoga, 3 law firms). Tracker and workflow: https://app.notion.com/p/444d92dfb62981e4b80ec906bffc30b8

## Open questions
- Contract review: accountant only, or a lawyer too? Decide after the accountant conversation.
- Food: which product, if any, fits them?
