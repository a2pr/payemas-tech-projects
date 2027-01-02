# LGPD and cold outreach by WhatsApp and email (B2B, Brazil)

Draft 2026-12-30, AI — needs human review

What the law and the platforms say about Payemas Tech contacting Curitiba businesses we've never spoken to, using contact data they published. **Not legal advice.** It summarises primary sources so Andres can decide what risk to accept. Items Andres must decide are marked **DECIDE**.

## How it was checked
- **Verified** = read on the live source page on 2026-12-30 (law text, ANPD guide PDF, DOU, WhatsApp policy, CFM PDF, Receita metadata PDF). Quotes are copied from that text.
- **Verified (summary)** = read on the live page through a summarising fetch tool; the gist is right, the wording may not be exact. Open the page before quoting it.
- **Unverified** = from search snippets or secondary sites only. Don't rely on it.
- **Interpretation** = our reading, not stated in any source. A lawyer could disagree.

## Short answer
1. LGPD covers our outreach whenever the contact identifies a person: the owner's name, a personal mobile, `ana@estudio.com.br`, and almost everything about an MEI. A generic company line or `contato@` alone is closer to company data, but in practice treat every lead as personal data. **(Interpretation from art. 5 I)**
2. The usable legal basis is **legítimo interesse** (art. 7 IX + art. 10 I: "apoio e promoção de atividades do controlador"). It needs: a concrete purpose, only the data strictly needed, transparency, a way to object, and a documented balancing test. **(Verified)**
3. Data the business published itself (Google Maps, Instagram bio, its site) can be used without consent, but only in line with why it was published, and the owner keeps every right. **(Verified, art. 7 §3, §4, §7)**
4. The ANPD's own examples of legítimo interesse for promotion all involve a **prior relationship** (students, employees) and an unsubscribe option in every message. We have no prior relationship, which weakens the "legítima expectativa" factor. No ANPD text found on cold B2B prospecting specifically. **(Verified that the examples say this; "nothing on cold B2B" = not found in the sources checked)**
5. **WhatsApp's Business Policy is stricter than LGPD:** it says to contact people only if they gave you their number **and** opted in. A cold first WhatsApp message breaks that rule as written, whatever LGPD allows. The practical risk is the account being restricted after blocks/reports. **(Verified)** **DECIDE.**

## 1. Is it personal data? (art. 5 I)
- "dado pessoal: informação relacionada a pessoa natural identificada ou identificável" **(Verified)**
- LGPD applies to processing "por pessoa natural ou por pessoa jurídica de direito público ou privado" (art. 1) and art. 4 has no B2B exception. **(Verified)**
- Company data (razão social, CNPJ, a company landline) is not about a natural person. But a lead row usually holds the owner's first name, a mobile that is often personal, and an email with a name in it. MEI data is essentially one person's data. **(Interpretation)**
- Consequence: run the whole outreach as personal-data processing. It costs little: the steps below.

## 2. Legal basis: legítimo interesse (art. 7 IX, art. 10)
Law text **(Verified)**, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm:
- Art. 7 IX: "quando necessário para atender aos interesses legítimos do controlador ou de terceiro, exceto no caso de prevalecerem direitos e liberdades fundamentais do titular que exijam a proteção dos dados pessoais"
- Art. 10 caput: "O legítimo interesse do controlador somente poderá fundamentar tratamento de dados pessoais para finalidades legítimas, consideradas a partir de situações concretas, que incluem, mas não se limitam a:"
- Art. 10 I: "apoio e promoção de atividades do controlador"
- Art. 10 §1: "Quando o tratamento for baseado no legítimo interesse do controlador, somente os dados pessoais estritamente necessários para a finalidade pretendida poderão ser tratados."
- Art. 10 §2: "O controlador deverá adotar medidas para garantir a transparência do tratamento de dados baseado em seu legítimo interesse."
- Art. 37: "O controlador e o operador devem manter registro das operações de tratamento de dados pessoais que realizarem, especialmente quando baseado no legítimo interesse."

ANPD, *Guia orientativo: Hipóteses legais de tratamento de dados pessoais: legítimo interesse*, fev/2024 **(Verified, PDF read in full on the key sections)**, https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_legitimo_interesse.pdf:
- Legítimo interesse "não pode ser usado como uma justificativa ampla e indefinida para condutas abusivas".
- Legítima expectativa factors (p. 23): "(a) a existência de uma relação prévia do controlador com o titular; (b) a fonte e a forma da coleta dos dados, isto é, se a coleta foi realizada diretamente pelo controlador, se os dados foram compartilhados por terceiros ou coletados de fontes públicas; (c) o contexto e o período de coleta dos dados; e (d) a finalidade pretendida..."
- Balancing test in 3 parts (Annex II model): **Parte 1 finalidade, Parte 2 necessidade, Parte 3 balanceamento e salvaguardas**, the last including "Salvaguardas e mecanismos de opt-out e de oposição" and the question whether there is a "canal de fácil acesso, por meio do qual os titulares podem exercer os direitos previstos na lgpd, em especial os de se descadastrar, de opor ao tratamento e de solicitar o término da operação e a eliminação de seus dados pessoais".
- The test can be "breve ou simplificado, como nos casos em que é claramente identificada a existência de baixo impacto aos direitos dos titulares" (p. 30). The ANPD model "não é de uso obrigatório".
- Documenting it is "uma boa prática e medida recomendável" (p. 31), tied to art. 6 X and art. 37.
- Example 5 (university emailing promotions to its own students) is accepted partly because of "uma relação prévia" and "opção de descadastramento nas próprias mensagens". Example 6 (third-party course promo to employees) also requires "mecanismo de descadastramento".

What this means for us **(Interpretation)**: low-volume, personalised B2B contact about a service relevant to the business's own website is a plausible "promoção de atividades do controlador" with low impact. The weak point is (a): no prior relationship. The salvaguardas (say who we are, where we got the contact, opt-out in every message, stop at once, keep little data) are what carry the balance.

## 3. Public business contact data (Google Maps, Instagram, CNPJ)
Law text **(Verified)**:
- Art. 7 §3: "O tratamento de dados pessoais cujo acesso é público deve considerar a finalidade, a boa-fé e o interesse público que justificaram sua disponibilização."
- Art. 7 §4: "É dispensada a exigência do consentimento previsto no caput deste artigo para os dados tornados manifestamente públicos pelo titular, resguardados os direitos do titular e os princípios previstos nesta Lei."
- Art. 7 §7: later processing for new purposes is allowed "desde que observados os propósitos legítimos e específicos para o novo tratamento e a preservação dos direitos do titular".

Per source **(Interpretation)**:
- **Google Maps / Business Profile, the business's own site:** published by the business so people can contact it commercially. A business offer to a business is close to that purpose. Strongest case.
- **Instagram bio (business account):** same, if it's the business's contact button or bio. Don't use the owner's personal profile or followers' data.
- **CNPJ open data (Receita Federal):** the dataset includes "TELEFONE 1", "TELEFONE 2" and "CORREIO ELETRÔNICO: CONTÉM O E-MAIL DO CONTRIBUINTE", and the partner CPF is "descaracterizado por meio da ocultação dos três primeiros dígitos e dos dois dígitos verificadores" **(Verified, metadata PDF)**, https://www.gov.br/receitafederal/dados/cnpj-metadados.pdf. That email/phone was given to the tax authority to register the company, not to receive sales messages, and is often the accountant's or the owner's personal one. Weakest case under §3. Use CNPJ data to **find** new businesses, then contact them through the channel they published themselves (Maps, Instagram, site). **Recommendation.**
- Never buy or scrape lists, never use data from a client's site or a referral partner's customer list for outreach.

## 4. Opt-out, rights and the channel for them
- Art. 18 §2: "O titular pode opor-se a tratamento realizado com fundamento em uma das hipóteses de dispensa de consentimento, em caso de descumprimento ao disposto nesta Lei." **(Verified)** Art. 18 also gives access and deletion rights (IV: "anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados em desconformidade"). **(Verified)**
- Small agents: Resolução CD/ANPD nº 2/2022 **(Verified, DOU)**, https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-2-de-27-de-janeiro-de-2022-376562019:
  - Art. 2 I covers "microempresas, empresas de pequeno porte, startups..." (Payemas Tech's Simples Nacional CNPJ likely qualifies; **DECIDE/confirm with the accountant** that revenue is under the LC 123/2006 limit).
  - Art. 11: small agents "não são obrigados a indicar o encarregado", but "§ 1º ... deve disponibilizar um canal de comunicação com o titular de dados".
  - Art. 9: the art. 37 record can be kept "de forma simplificada".
  - Art. 3 I: the benefits don't apply to "tratamento de alto risco". Our outreach (no sensitive data, no large scale) shouldn't be high risk. **(Interpretation)**
- ANPD guide: the opt-out must be easy, and the titular can ask to end the processing and delete data; if not answered, can petition the ANPD. **(Verified)**
- Email self-regulation: CAPEM (Código de Autorregulamentação para a Prática de E-mail Marketing, 2009, backed by CGI.br) requires an opt-out in every email and honouring it within 2 business days. **(Unverified: only secondary sources found, e.g. https://tiinside.com.br/en/22/09/2009/CGI-BR-creates-code-that-regulates-email-marketing/; it's voluntary, not law.)**
- Sanctions for reference: art. 52 I "advertência", II "multa simples, de até 2% ... limitada, no total, a R$ 50.000.000,00". **(Verified, I and II; the sentence continues on the page)**

## 5. WhatsApp Business policy
https://business.whatsapp.com/policy (redirects to https://whatsappbusiness.com/pt-br/policy/) **(Verified)**:
- Applies to "O app WhatsApp Business" as well as the Platform, so it covers the free app Andres will use.
- "You may only contact people on WhatsApp if: (a) they have given you their mobile phone number or username; and (b) you have received opt-in permission from the recipient confirming that they wish to receive subsequent messages or calls from you." (The PT page served this sentence in English on 2026-12-30.)
- "Você deve respeitar todas as solicitações (dentro e fora do WhatsApp) feitas por uma pessoa que deseja bloquear, descontinuar ou, de alguma outra forma, deixar de receber suas comunicações enviadas por meio do WhatsApp."
- "Poderemos restringir ou remover seu acesso ao WhatsApp Business ... se você receber uma quantidade significativa de feedback negativo".
- "Mantenha um perfil do WhatsApp Business com informações de contato do suporte ao cliente ... Mantenha todas as informações corretas e atualizadas."

Reading **(Interpretation)**: a number on Google Maps was published for customers, not "given to you" with opt-in for your messages. So a cold WhatsApp first message is outside the policy. Enforcement in practice is about blocks and reports, so the risk is to the agency's WhatsApp number, not a fine. Options:
- **A. Warm or permission first (lowest risk):** warm intros (week 1 plan), in person, email first, or a first WhatsApp that only asks permission ("Posso te mandar 3 pontos que vi no site de vocês?") and sends the findings after a yes. `message-templates.md` has this variant.
- **B. Cold with findings (plan as written, week 3):** 10 tailored messages a week, opt-out line, stop at once. Accepts the policy risk.
- **Decided 2026-12-30:** A for cold leads (template A3), B only for warm or referred leads.

## 6. Segments with their own rules (for the sites we'd build, not for our outreach)
- **Lawyers, OAB Provimento 205/2021** **(Verified (summary))**, https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021: publicity must be "meramente informativa" with "discrição e sobriedade"; no "promessa de resultados"; no mention of fees/payment terms or discounts; "captação de clientela" is defined as active marketing "que ... se destinam a angariar clientes". So our pitch to lawyers can't promise "mais clientes" and their site can't publish prices.
- **Doctors, Resolução CFM 2.336/2023** **(Verified, PDF)**, https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf: published DOU 13/09/2023. Art. 4: every publicity piece must have "nome, número(s) de registro(s) no(s) CRM(s) ... acompanhados da palavra MÉDICO" and the specialty with "RQE". Art. 9 VI allows "informar sobre valores de consultas, meios e formas de pagamento". Several bans on "induzindo à garantia de resultados". Dentists (CFO) and psychologists (CRP) have their own rules: **not checked**.

## Do's and don'ts
**Do**
- Contact only through a channel the business published itself (Maps, its site, Instagram business bio).
- Say in the first message who you are (name, Payemas Tech, Curitiba), why you're writing, and where you got the contact.
- Put the opt-out line in every first message and every follow-up; honour it the same day.
- Keep a "Não contatar" status in the tracker, with only the business name, the channel and the date. **(Interpretation: keeping this minimum is what lets you not contact them again)**
- Keep tracker data to: business name, segment, neighbourhood, public business phone/email/Instagram, site, owner first name if public, findings, stage, dates.
- Write a 1-page balancing test (ANPD Annex II model, simplified) and a simplified record of processing before the first cold message. AI can draft both.
- Have a contact channel for data requests (the agency email) and a short privacy notice page to link to.
- Delete leads after the nurture check-in if there is still no reply (6 months, decided 2026-12-30).
- Keep volume low and messages individual (10/week is fine).

**Don't**
- Use CNPJ open-data emails/phones for the first contact.
- Buy, scrape or share lead lists; add leads to broadcast lists or groups.
- Message personal profiles, staff or customers of the business.
- Send more than 3 tries (first + 2 follow-ups) before nurture.
- Collect sensitive data (health, etc.) in the tracker.
- Promise results; for lawyers and doctors, follow the OAB/CFM limits above.
- Argue with someone who says stop. Reply once to confirm, then stop.

## The opt-out line
For WhatsApp (end of every message):
> Se não quiser mais receber mensagens minhas, é só responder "parar" que eu não volto a escrever.

For email (footer of every email):
> Encontrei seu contato no \<Google Maps / site / Instagram> de vocês. Se não quiser receber outros e-mails, é só responder "parar" e eu removo seu contato. Como tratamos dados: \<link do aviso de privacidade>.
> Payemas Tech · CNPJ 39.890.150/0001-53 · Curitiba/PR

Reply when someone opts out:
> Combinado, não vou mais entrar em contato. Desculpe o incômodo e obrigado pela atenção!

## First-message wording requirements
Every first message (WhatsApp or email) must:
1. Name the sender and the company: "Andres, da Payemas Tech, de Curitiba".
2. Say why: a quick look at the business's online presence, with the 3 findings.
3. Say where the contact came from ("vi seu contato no Google Maps / no Instagram").
4. Be about the business, not the person (no personal remarks).
5. Carry no attachment or link that isn't ours or the business's own (no shorteners).
6. End with the opt-out line.
7. Email only: real sender address, a subject that matches the content, the CNPJ in the footer, a link to the privacy notice.
8. Lawyers: no "mais clientes", no promised results. Health: no promised results.
9. Never more than 3 tries, the follow-ups also carry the opt-out line.

## Sources
| Source | URL | Status |
|---|---|---|
| Lei 13.709/2018 (LGPD), consolidated text | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | Verified (art. 1, 4, 5 I, 7 IX §3 §4 §7, 10, 18 §2 IV, 37, 41, 52 I-II) |
| ANPD, Guia orientativo legítimo interesse, fev/2024 | https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_legitimo_interesse.pdf | Verified |
| Resolução CD/ANPD nº 2/2022 (small agents), DOU | https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-2-de-27-de-janeiro-de-2022-376562019 | Verified (art. 2 I, 3, 9, 11) |
| Receita Federal, CNPJ open data metadata | https://www.gov.br/receitafederal/dados/cnpj-metadados.pdf | Verified |
| WhatsApp Business Policy | https://whatsappbusiness.com/pt-br/policy/ | Verified |
| OAB Provimento 205/2021 | https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021 | Verified (summary) |
| Resolução CFM 2.336/2023 | https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf | Verified |
| CAPEM (email self-regulation) | https://tiinside.com.br/en/22/09/2009/CGI-BR-creates-code-that-regulates-email-marketing/ | Unverified (secondary source) |

## Decided 2026-12-30
- **WhatsApp:** option A (permission first, template A3) for cold leads; B only for warm or referred leads.
- **LGPD risk accepted** under legítimo interesse, carried by the safeguards. They are part of the workflow (`consultancy-agency.md`, stages 1–3 and Nurture).
- **Do's and don'ts accepted** as the outreach rules.
- **Retention:** unanswered leads are deleted 6 months after the last message.
- **Privacy notice:** lives on the company site (rank 6). Until it is up, cold outreach is WhatsApp only; emails wait for the link.
- **Deferred to the end of the line:** accountant check on small-agent status, and the lawyer review.
- **Before the first cold message (week 3):** the to-dos in `consultancy-setup.md` → "LGPD before cold outreach".

## Open questions for Andres
1. ~~**Data-request email:** which agency email is the channel for data requests?~~ Decided 2026-12-30: a2payema.work@gmail.com until `/privacidade` is live, then contato@payemastech.com.br
2. Deferred: small-agent status (accountant) and lawyer review.
