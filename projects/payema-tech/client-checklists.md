# Proposal template, onboarding and handover checklists

Draft 2027-01-01, AI. Reviewed and approved by Andres 2027-01-01

Workflow stages 5 (Proposal), 7 (Onboarding) and 9 (Handover) from `consultancy-agency.md`, plus the exit handover when a client leaves. The contract is `contract-template.md`; the onboarding form and the client-site privacy template are rank 4 (`consultancy-operations.md`). Until the form exists, ask for the onboarding items by WhatsApp.

## 1. Proposal (PT, stage 5)

Send within 48 h of the call as a Notion page (duplicate the template, share the link; Notion's Export → PDF if the client wants a file), with a short WhatsApp message. Once the company site is live: `payemastech.com.br/proposta/<random code>` instead (rank 6, `company-site.md`). Follow up on day 3 and day 10. Valid 15 days; expired or rejected → Lost in the tracker with the reason, then Nurture.

Number: `<AAAA-NN>`, the year plus a sequence (`2027-01`, `2027-02`…). The contract uses the same number and its Anexos are I, II… under it. Write it in the tracker row's **Notes** field.

Placeholders: `<nome>` · `<estúdio>` · `<achado 1-3>` from the audit (Findings field in the tracker) · `<data>` · `<validade>` = `<data>` + 15 days.

> # Proposta para \<estúdio>
> Proposta nº \<AAAA-NN> · \<data> · válida até \<validade>
> Payemas Tech · Andres · +55 41 99536-1821
>
> ## O que encontrei
> 1. \<achado 1>
> 2. \<achado 2>
> 3. \<achado 3>
>
> ## O que proponho
> **\<produto>** — \<uma frase com o resultado para o negócio, por exemplo "o \<estúdio> aparece no Google quando alguém procura aula de dança no \<bairro>">
> - Inclui: \<itens do Anexo>
> - Não inclui: \<itens do Anexo>
> - Prazo: \<1 a 2 semanas> depois de receber o material
>
> \<repetir o bloco para cada produto. Site (produto 1): hospedagem (produto 3) entra como item, o plano de manutenção como opção>
>
> ## Investimento
> | Serviço | Valor |
> |---|---|
> | \<produto> | R$\<valor> |
> | Hospedagem | R$\<valor>/mês |
> | Opcional: plano de manutenção (inclui a hospedagem) | R$450/mês |
>
> Pagamento por Pix (CNPJ 39.890.150/0001-53): \<50% na assinatura e 50% na entrega | 70% na assinatura e 30% na entrega>. Planos mensais pagos até o dia 5 de cada mês.
>
> \<só produto 1, sempre mostrar as duas opções:>
> **Opção 1, preço cheio:** R$\<1.200 | 1.800>, com hospedagem a partir de R$\<60>/mês.
> **Opção 2, entrada reduzida:** R$\<600 | 900> na assinatura com o plano de manutenção por 6 meses (R$450/mês). Se o plano for cancelado antes dos 6 meses (contados do site no ar), é cobrada a parte do restante do site proporcional aos meses que faltam.
>
> \<só produto 2:> Antes de qualquer pagamento, vocês criam um usuário para mim no site, na hospedagem e no domínio. Eu confirmo o acesso em até 1 dia útil, sem custo.
>
> ## Como funciona
> 1. Você aceita a proposta, assinamos o contrato e você faz o primeiro Pix.
> 2. Você preenche o formulário e me envia o material em até 7 dias.
> 3. Eu entrego para revisão. Você tem 2 rodadas de ajustes.
> 4. Você aprova e faz o segundo Pix. O site vai ao ar no mesmo dia.
> 5. Você recebe um vídeo curto de treinamento e os números de antes e depois.
>
> ## Próximo passo
> Para aceitar, é só responder "aceito" no WhatsApp até \<validade>. Eu envio o contrato no mesmo dia, para assinatura pelo gov.br. O trabalho começa com o contrato assinado e o primeiro Pix.

Don't put the annual prepay (12 for 11) here: it's offered at delivery.

## 2. Onboarding checklist (stages 6–7)

### Before work starts
- [ ] "Aceito" received → contract sent the same day, with the proposal's number
- [ ] Contract filled in from the proposal, one Anexo per product bought (monthly due day: 5 unless agreed otherwise), signed by both on gov.br (header "Versão em revisão" until the accountant has reviewed it)
- [ ] First Pix received (50%, or 70% up to R$1.000). Product 2: only after the access check passed
- [ ] Nota fiscal issued for the first payment
- [ ] Update the client's tracker row: **Stage** = `6. Won`, **Value (BRL)** = the signed amount, **Product fit** = the products bought, **Next step** = "Kickoff" with **Next step date** = the kickoff day
- [ ] Create a WhatsApp group for the project, named "\<estúdio> · Payemas Tech": you, the client and anyone who sends material or approves text (for example a receptionist or partner). Material, approvals and the day 7/14/21 reminders all go there, so nothing gets lost in private chats. If only the owner is involved, the normal chat is enough

### Kickoff (day 0)
- [ ] Questionnaire sent first (the onboarding form, rank 4; until then, the list below by WhatsApp), with the LGPD notice and consent. A call only if the client has questions
- [ ] "Before" snapshot saved to the client's page: product 1 = screenshot of the Google search for their name + neighbourhood, and the Business Profile state (missing, or number of reviews); product 2 = PageSpeed Insights mobile screenshot
- [ ] Material deadline stated: **7 days** from today. Reminders on days 7, 14 and 21 set as the tracker's next step; day 30 = formal closing notice
- [ ] Reminded: **no passwords in the form or in messages**. Users for us, or a one-time link (Bitwarden Send)

### What to ask for, by product
**Every client**
- [ ] Official name, CNPJ/CPF, address, phone, hours
- [ ] Data for the nota fiscal (the list from `accountant-brief.md` Q6b; until answered: CNPJ/CPF, address, email)
- [ ] Who approves the text, and their lawyer or council advisor, if any (CFM/OAB: registration number for the pages)

**Product 1 (site)**
- [ ] Questionnaire answers: services, prices, about, what makes them different, what customers ask most
- [ ] Look and ideas (ask in PT, all optional):
  - "Tem cores que você gostaria de ver no site? Ou cores que não quer de jeito nenhum?"
  - "Tem 2 ou 3 sites (de qualquer área) que você acha bonitos? Manda os links e o que gostou em cada um."
  - "Em 3 palavras, como o site deve passar a sensação do \<estúdio>? (por exemplo: acolhedor, moderno, energético)"
  - "Tem alguma ideia, seção ou detalhe que você quer muito no site?"
  - No answer → use the colours of the logo and the Instagram feed
- [ ] Logo (or "none": we use the name in text); photos, or OK to use up to 5 free stock photos
- [ ] Instagram handle; access for the embed if used
- [ ] CNPJ/CPF for registering the `.com.br` at registro.br in the client's name; client pays registro.br; we're added as technical contact
- [ ] Google Business Profile: we're added as manager, or a Gmail to create it

**Product 2 (audit + fixes)**
- [ ] Access check passed before payment (contract clause 9): WordPress admin user, hosting sub-account, domain technical contact
- [ ] Full report delivered before any fix starts; fix list agreed

**Product 3 / 4 (hosting, care plan)**
- [ ] registro.br technical contact
- [ ] Monthly Pix day agreed; billing reminder set (rank 4 task)
- [ ] Backup and uptime alert added for the site (`scripts/` backup script, `projects/alerting.md`)

**Product 5 (SEO técnico)**
- [ ] Official name, address and phone confirmed exactly as they should appear everywhere
- [ ] Gmail account for the profile
- [ ] GBP verification guide (PDF + video, rank 4) sent; client does the verification step

### Ready to build
- [ ] Everything above received → tracker Stage `8. Delivery`, delivery date counted from today

## 3. Handover checklist (stages 8–9)

### Final checks before sending for review
- [ ] PageSpeed Insights mobile 90+ (PSI, not local Lighthouse). Save the screenshot for the before/after
- [ ] Phone view checked on a real phone (or the headless screenshot command in `.claude/CLAUDE.md`)
- [ ] Every link and WhatsApp button works; forms send and arrive
- [ ] HTTPS and security headers on; no mixed content
- [ ] Titles, meta, `LocalBusiness` schema, sitemap submitted in Search Console
- [ ] Google Business Profile links to the site (product 1, product 5)
- [ ] Privacy policy + cookie notice page live (product 1; product 2 if it was missing)
- [ ] Regulated segments: CFM = name + CRM on every page; OAB = informative copy, no promised results. A full checklist is written when the first health or law client signs (`consultancy-operations.md`)

### Review and approval
- [ ] Round 1 sent; consolidated list due in 5 business days (legal review inside this round); WhatsApp reminder on business day 3 (contract 4.3)
- [ ] Round 2 sent, if needed. Anything new → separate quote
- [ ] Client approves the text in writing (WhatsApp is enough)

### Handover (approval → second Pix → go live, same day)
- [ ] Second Pix received (50%, or 30% up to R$1.000); nota fiscal issued
- [ ] Go live
- [ ] Training video sent: the generic one for the product (recorded once: how to ask for changes, how to read the monthly report, how to update the Business Profile). A client-specific clip only if something is unusual
- [ ] Before/after numbers sent, against the kickoff snapshot (PSI score, load time, Google presence)
- [ ] Source code by Google Drive, **only if fully paid**. Half-price setup: after 6 months from go-live or after the deferred balance is paid
- [ ] Hosting or care plan start date confirmed; annual prepay (12 for 11) offered
- [ ] Ask for a Google review on the Payemas Tech Business Profile, plus written permission to quote it on the site and use the project as a case study
- [ ] Referral from a partner? Pay the 10% referral fee after this last payment
- [ ] Fill in **Hours** (real hours worked) on the tracker row. The first 2–3 clients correct the hour estimates in `consultancy-agency.md`
- [ ] Tracker: Stage `10. Recurring`, or Nurture if no plan; next step = first monthly report by the 5th, or the 90-day review

## 4. Exit handover (client leaves, within 7 days)

Contract clause 14. Start the day the client says they're leaving (after the notice period, if one applies).

- [ ] Minimum term checked: care plan 3 months (6 with the half-price setup). Half-price setup before 6 months from go-live → invoice the pro rata deferred balance, 1/6 per full month short (clause 8.2). Leaving a normal plan early → the months left to the minimum (6.5); annual prepay → refund months not started at the full monthly price
- [ ] Last backup taken and sent with the site files
- [ ] Source code by Google Drive (if fully paid)
- [ ] Domain: confirm it's in the client's name; remove us as technical contact, or hand the technical contact to their new supplier
- [ ] Hosting: site moved or files delivered; DNS handed over; our hosting stays up for at most 14 days after the handover (contract 14.1), then removed
- [ ] All our access removed: site admin, hosting sub-account, registro.br, Google Business Profile, Instagram; ask the client to confirm
- [ ] Our copies of their data deleted (clause 14.2), except notas fiscais
- [ ] Backup and uptime alert for the site turned off
- [ ] Short, friendly closing message: what was handed over, and that they can come back
- [ ] Tracker: note why they left; Nurture +90 days

## Decided (grill session 2027-01-01)
1. Proposal: a Notion page per proposal, shared by link, PDF via Notion's export. After the company site launches: `payemastech.com.br/proposta/<random code>`, unlinked, noindex, print stylesheet for "Salvar como PDF" (task in `company-site.md`).
2. "Aceito" on WhatsApp accepts; the contract goes out that day; work starts after the gov.br signature and the first Pix.
3. One number `AAAA-NN` for the proposal and the contract, Anexos I, II… under it, written on the tracker row.
4. Product 1 proposals always show the full price and the half-price option.
5. Hosting is a line item, the care plan an option; the annual prepay only at delivery.
6. Kickoff: questionnaire first, a call only if the client has questions.
7. "Before" snapshot at kickoff (product 1: Google search + Business Profile; product 2: PSI).
8. Approval → second Pix → go live the same day.
9. One generic training video per product, recorded once.
10. Testimonial = Google review on the Payemas Tech Business Profile + permission to quote; a workflow step (stage 9).
11. **Hours** number property on the Outreach tracker, filled in at handover.
12. Regulated segments: the inline CFM/OAB lines for now; full checklist with the first health or law client.
13. When a client leaves, our hosting stays up for at most 14 days after the handover (contract 14.1).
