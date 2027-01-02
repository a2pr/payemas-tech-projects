# LGPD papers: balancing test, record of processing, privacy notice (PT)

Draft 2027-01-02, AI — needs human review. Rank 4, due 2027-01-18 (`consultancy-operations.md` → LGPD).
Three documents the outreach rules in `lgpd-cold-outreach.md` ask for before the first cold message: (1) the legítimo interesse balancing test, (2) the simplified record of processing (art. 37), (3) the privacy notice for `/privacidade` on the company site (rank 6). Written in Portuguese because the lawyer and the ANPD read them in Portuguese. **Not legal advice**; the lawyer review is deferred (rank 4).

Facts used: tracker fields from the Outreach tracker schema (Notion, read 2027-01-02); rules, retention and channels from `lgpd-cold-outreach.md` and its Decided section; what `/audit-pass` calls from `.claude/skills/audit-pass/audit_pass.py` (the lead's own site, registro.br RDAP, Google PageSpeed API with the site URL only). Items marked **[confirmar]** are guesses for Andres, the accountant or the lawyer.

## How they connect

```
lgpd-cold-outreach.md (rules, decided 2026-12-30)
        |
        +--> 1. Teste de balanceamento  (why legítimo interesse holds for outreach)
        |             |
        +--> 2. Registro das operações (every processing: leads, clients, inbound, opt-outs)
                      |
                      +--> 3. Aviso de privacidade --> company site /privacidade (rank 6) --> cold email allowed
```

---

## 1. Teste de balanceamento do legítimo interesse (prospecção B2B)

Modelo simplificado, baseado no Anexo II do Guia orientativo da ANPD sobre legítimo interesse (fev/2024). Versão 1, 2027-01-02.

**Controlador:** ANDRES ALEJANDRO PAYEMA RODRIGUEZ, empresário individual, nome fantasia Payemas Tech, CNPJ 39.890.150/0001-53.
**Tratamento avaliado:** encontrar pequenos negócios de Curitiba, avaliar a presença online deles e oferecer os serviços da Payemas Tech pelo canal de contato que o próprio negócio publicou.

### Parte 1. Finalidade
- **Interesse:** apoio e promoção das atividades do controlador (LGPD art. 10 I): oferecer sites, auditoria, hospedagem e manutenção a negócios para os quais o serviço é relevante.
- **Situação concreta:** até 8 negócios por semana, escolhidos um a um (estúdios de dança, pilates/yoga, escritórios de advocacia; saúde a partir do mês 2). Cada mensagem fala do site ou da presença online daquele negócio.
- **Legitimidade:** a atividade é lícita, o interesse é real e atual (a empresa começa a vender em janeiro de 2027), e o contato é sobre o negócio, não sobre a pessoa.

### Parte 2. Necessidade
- **Dados usados:** nome do negócio, segmento, bairro, telefone/WhatsApp, Instagram e site publicados pelo negócio, primeiro nome do responsável quando público, nota e número de avaliações no Google, pontos encontrados na análise do site, etapa e datas do contato.
- **Dados que não usamos:** CPF, endereço residencial, dados sensíveis, perfis pessoais, dados de clientes ou funcionários do negócio, contatos da base aberta do CNPJ (usada só para achar negócios novos, nunca para o primeiro contato).
- **Fonte:** só o que o negócio tornou público para ser contatado (Google Maps/Perfil da Empresa, site próprio, bio do Instagram comercial) (art. 7 §3 e §4), ou indicação de quem conhece o negócio.
- **Alternativa menos invasiva:** o perfil no Google e a página da oferta atraem quem já procura, mas não alcançam quem não procura. O primeiro contato frio por WhatsApp só pede permissão (modelo A3); os pontos encontrados vão depois de um "sim". É o mínimo para a prospecção funcionar.

### Parte 3. Balanceamento e salvaguardas
- **Legítima expectativa:** quem publica o telefone de um negócio espera contatos comerciais sobre o negócio. Ponto fraco: não há relação prévia (fator "a" do guia da ANPD). As salvaguardas abaixo compensam.
- **Impacto no titular:** baixo. Uma mensagem individual, no máximo 3 tentativas, sem dados sensíveis, sem decisão automática sobre a pessoa, sem compartilhamento para terceiros fazerem marketing.
- **Riscos:** incômodo com a mensagem; dado de contato pessoal (celular do dono) tratado como dado da empresa; vazamento da planilha de leads.
- **Salvaguardas:**
  1. Toda mensagem diz quem somos (Andres, da Payemas Tech, de Curitiba), por que escrevemos e onde achamos o contato.
  2. Toda mensagem e todo retorno trazem a opção de sair ("é só responder parar"). O pedido é atendido no mesmo dia: confirmamos uma vez e marcamos "Não contatar".
  3. No máximo 3 mensagens sem resposta (primeira + 2 retornos). Depois, um único contato após 90 dias, só se houver algo novo.
  4. Leads sem resposta são apagados 6 meses após a última mensagem. De quem pediu para sair guardamos só nome do negócio, canal e data, para não contatar de novo.
  5. Canal de direitos: e-mail em destaque no aviso de privacidade; acesso, correção e exclusão respondidos em até 15 dias.
  6. Volume baixo (8 por semana), sem listas compradas, sem disparo em massa, sem grupos ou listas de transmissão.
  7. Advogados e médicos: sem promessa de resultados (OAB Provimento 205/2021, CFM 2.336/2023).
  8. Dados guardados em contas protegidas por senha forte e verificação em duas etapas (Google, Notion, WhatsApp).

### Conclusão
O interesse do controlador prevalece sobre o impacto no titular, com as salvaguardas acima aplicadas em todo contato. Revisar se o volume passar de 20 contatos por semana, se entrar um canal novo (e-mail frio, ligação) ou se algum titular reclamar à ANPD.

Responsável: Andres A. Payema Rodriguez. Data: ____/____/2027. **[Andres assina ao aprovar]**

---

## 2. Registro simplificado das operações de tratamento (LGPD art. 37)

Forma simplificada permitida a agentes de pequeno porte (Resolução CD/ANPD nº 2/2022, art. 9). Sem encarregado indicado (art. 11); canal com o titular no item "Contato". Versão 1, 2027-01-02.

**Controlador:** ANDRES ALEJANDRO PAYEMA RODRIGUEZ (Payemas Tech), CNPJ 39.890.150/0001-53.
**Contato para titulares:** a2payema.work@gmail.com (até `/privacidade` entrar no ar; depois contato@payemastech.com.br).
**Porte:** agente de pequeno porte **[confirmar com o contador: receita dentro do limite da LC 123/2006]**.

| # | Operação | Titulares | Dados | Base legal | Fonte | Onde fica | Retenção |
|---|---|---|---|---|---|---|---|
| 1 | Prospecção e análise da presença online | Responsáveis por pequenos negócios (leads) | Nome do negócio, segmento, bairro, telefone/WhatsApp, Instagram, site, primeiro nome público, nota/avaliações no Google, pontos encontrados, capturas de tela do site, etapa, datas, observações | Legítimo interesse (art. 7 IX, art. 10 I), teste acima | Publicado pelo negócio (Maps, site, Instagram comercial) ou indicação | Notion (planilha de leads); WhatsApp Business; Gmail | 6 meses após a última mensagem sem resposta; vira cliente → linha 3 |
| 2 | Lista "Não contatar" | Quem pediu para não receber mensagens | Nome do negócio, canal, data do pedido | Legítimo interesse, para cumprir o pedido (art. 18 §2) | O próprio titular | Notion (planilha de leads) | Enquanto a prospecção existir |
| 3 | Proposta, contrato e cobrança | Clientes e seus representantes | Nome, CPF/CNPJ, endereço, e-mail, WhatsApp, valores, pagamentos Pix, notas fiscais | Execução de contrato (art. 7 V); obrigação legal para notas e registros fiscais (art. 7 II) | O cliente | Google Drive/Gmail; Notion (propostas); banco; sistema de nota fiscal da prefeitura | Contrato: duração + 5 anos; fiscal: prazo legal **[confirmar com o contador]** |
| 4 | Início do projeto e entrega (formulário, acessos, material) | Clientes e equipe indicada por eles | Respostas do formulário, logo, fotos, textos, usuários criados para nós (nunca senhas por mensagem) | Execução de contrato (art. 7 V) | O cliente | Google Drive; Notion; painéis do site/hospedagem do cliente | Até a entrega final; acessos removidos ao fim do contrato; material devolvido na saída |
| 5 | Contato iniciado pelo interessado (WhatsApp, e-mail, formulário do site quando existir) | Quem nos procura | Nome, telefone/e-mail, mensagem | Procedimentos preliminares a contrato, a pedido do titular (art. 7 V) | O próprio titular | WhatsApp Business; Gmail; Notion se virar lead | 6 meses sem continuidade; vira cliente → linha 3 |
| 6 | Análise de visitas ao site da Payemas Tech (Google Analytics 4) | Visitantes do site | Identificador do cookie, páginas vistas, dispositivo, cidade aproximada | Consentimento (art. 7 I): o GA4 só carrega depois de "Aceitar" no aviso de cookies; a escolha pode ser mudada no rodapé | O próprio visitante | Google (EUA) | Padrão do GA4 **[definir no rank 6: 2 ou 14 meses]** |
| 7 | Sites e hospedagem que operamos para clientes | Visitantes dos sites dos clientes | O que o site do cliente coletar (ex.: formulário de contato) | Aqui somos **operador**; o cliente é o controlador (cláusula LGPD do contrato) | Visitantes | Hospedagem (Firebase/HostGator) | Conforme instrução do cliente; apagado na saída |

**Operadores e transferência internacional:** Notion Labs (EUA), Google (Gmail, Drive; a API PageSpeed recebe só o endereço do site), Meta (WhatsApp Business), Anthropic (o assistente de IA usado na análise dos sites lê a planilha de leads, sem dados sensíveis), hospedagem (Firebase/Google, HostGator), Google Analytics no site da empresa. Todos guardam dados fora do Brasil **[confirmar com o advogado: base para a transferência internacional (art. 33) e as cláusulas-padrão da ANPD — não verificado nesta versão]**.

**Segurança:** contas com senha forte e verificação em duas etapas (Google, Notion, WhatsApp); notebook com disco criptografado (LUKS); nada de senha de cliente em mensagem, planilha ou formulário; dado sensível nunca entra na planilha; acessos de clientes removidos ao fim.

**Incidentes:** se houver vazamento, avisar os titulares afetados e avaliar comunicação à ANPD (art. 48); o contrato com clientes prevê aviso em até 24 h para sites que operamos.

Revisão: a cada 6 meses ou quando entrar uma ferramenta ou canal novo.

---

## 3. Aviso de privacidade (para `/privacidade` no site da empresa)

Plain Portuguese, same tone as `one-page-offer.md`. Publish on the company site (rank 6); until then, emails can't go out (decided 2026-12-30).

> # Aviso de privacidade
>
> Última atualização: \<data de publicação>
>
> A Payemas Tech (Andres Alejandro Payema Rodriguez, empresário individual, CNPJ 39.890.150/0001-53) faz sites, auditoria, hospedagem e manutenção para pequenos negócios de Curitiba. Este aviso explica quais dados usamos, por quê e como você pode pedir para ver, corrigir ou apagar os seus.
>
> Endereço para correspondência: Avenida Ephigênio Salles, 1299, Aleixo, Manaus/AM, CEP 69060-020 (sem atendimento presencial).
>
> ## Se entramos em contato com o seu negócio
> Procuramos negócios pelo que eles mesmos publicam: Google Maps, site e Instagram comercial. Guardamos só o necessário para falar sobre o seu negócio: nome do negócio, bairro, telefone ou WhatsApp, Instagram e site publicados, o primeiro nome do responsável quando aparece publicamente e o que observamos no site ou no perfil do Google.
>
> A base legal é o legítimo interesse (LGPD, art. 7º, IX): oferecer um serviço útil para o seu negócio. Fizemos uma avaliação para garantir que isso não pesa sobre os seus direitos. Por isso:
> - toda mensagem diz quem somos e onde achamos o contato;
> - mandamos no máximo 3 mensagens sem resposta;
> - se responder "parar", não escrevemos mais, no mesmo dia;
> - sem resposta, apagamos os dados 6 meses depois da última mensagem. De quem pediu para sair, guardamos só o nome do negócio, o canal e a data, para não entrar em contato de novo.
>
> Não compramos listas, não usamos dados sensíveis e não passamos seus dados para outras empresas fazerem propaganda.
>
> ## Se você é cliente ou nos procurou
> Usamos seus dados de contato, do contrato e de pagamento para fazer a proposta, o contrato, o serviço e a nota fiscal (LGPD, art. 7º, II e V). Guardamos pelo tempo do contrato e pelo prazo que a lei fiscal exige. Senhas nunca são pedidas por mensagem: você cria um usuário para nós e ele é removido quando o trabalho termina.
>
> ## Onde os dados ficam
> Usamos ferramentas de empresas que guardam dados fora do Brasil: Notion (organização), Google (e-mail, arquivos, hospedagem e análise de visitas) e WhatsApp (mensagens). Usamos ferramentas de inteligência artificial para executar parte dos nossos processos, como a análise de sites. Essas ferramentas só recebem o necessário para o serviço funcionar.
>
> ## Cookies neste site
> Usamos o Google Analytics para saber quantas pessoas visitam o site e quais páginas leem, só se você clicar em "Aceitar" no aviso de cookies. Se clicar em "Recusar", ele não é carregado. Você pode mudar a escolha a qualquer momento no link "Preferências de cookies", no rodapé. Não usamos cookies de propaganda.
>
> ## Seus direitos
> Você pode pedir a qualquer momento: confirmar se temos dados seus, ver quais são, corrigir, apagar, ou se opor ao contato. Escreva para **\<contato@payemastech.com.br>** ou responda "parar" no WhatsApp. Respondemos em até 15 dias. Se não ficar satisfeito, você pode reclamar à ANPD (www.gov.br/anpd).
>
> ## Mudanças
> Se este aviso mudar, a data no topo muda junto.

---

## Decided (grill session 2027-01-02)
1. Two-step verification on Google, Notion and WhatsApp (Andres turns it on; task in `consultancy-operations.md`). Safeguard 8 stays.
2. Laptop disk is encrypted (LUKS, checked 2027-01-02); the record says so.
3. The Manaus address is an office: the notice gives it as a mailing address only, "sem atendimento presencial".
4. Company site uses Google Analytics 4, loaded only after "Aceitar"; banner with equal-weight Aceitar/Recusar and a "Preferências de cookies" footer link. Record row 6 added (consent, art. 7 I). Built in rank 6 (`company-site.md`) and reused as the client-site cookie template.
5. Notice wording on AI: "Usamos ferramentas de inteligência artificial para executar parte dos nossos processos".
6. Contract and fiscal retention: one question in the 2027-01-04 accountant email; the answer goes to rank 4's accountant's answers task.
7. Art. 33 transfer basis, ANPD standard clauses and the AI detail join the lawyer review before the first paid client; [confirmar] tags stay until then.
8. Approval: Andres reads this file before 2027-01-18 and says "approved"; then the 3 rank 4 tasks get ticked and §1 is signed and dated. The lawyer may change the wording later.

## Open questions for Andres
1. ~~**2FA:** are Google, Notion and WhatsApp all on two-step verification?~~ Decided: turn it on for all three.
2. ~~**Laptop disk encryption:** is the disk encrypted?~~ Checked: yes (LUKS).
3. ~~**Address in the notice:** keep it out, or add "Manaus/AM"?~~ Decided: office address, for mail only.
4. ~~**Cookies line:** fill it in when the company site's stack is picked.~~ Decided: GA4 with a consent banner.
5. ~~**For the lawyer:** international transfer basis, the 5-year retention, the AI detail.~~ Decided: retention to the accountant (Monday email), the rest to the lawyer review.
