# Serverless lead API (rank 7)

Notion: https://app.notion.com/p/43fd92dfb629816db62afe94e8a50c3e
Learning dependency (L2): https://app.notion.com/p/421d92dfb6298096ba88c98375047f5a
Status: **planned**. Starts after L2 (end of week 3) and once the rank 6 contact page has a form to point at. Estimate: about 7 h (6 h + about 1 h to set up a new personal AWS account).

## Goal
- One public endpoint, `POST /leads`, that the company site's contact form (rank 6) and later the audit tool (rank 8) post to.
- Each lead is stored and posted to Discord `#leads` (decided 2026-12-27), so nothing gets lost in an inbox. Failures still go to `#alerts`.
- Cost: about $0/month (Lambda, HTTP API and DynamoDB free tier at this volume).
- The repo doubles as the template for rank 9 (finance API): same deploy file, same CI, same layout. Copy it, don't build a shared library.
- In scope: the API repo, its CI, the OpenAPI spec. Out of scope: the form itself (rank 6 Notion page) and the audit tool's call (rank 8 Notion page).

## How everything connects
```
  payemastech.com contact form (rank 6)         audit tool (rank 8, later)
        │ POST /leads {source:"site",...}            │ {source:"audit",...}
        └──────────────────────┬─────────────────────┘
                               ▼
              API Gateway HTTP API (throttle 5 req/s, CORS: site origin)
                               ▼
              Lambda  lead-api  (Node 22, one handler.mjs)
                 1. validate body (required fields, lengths, email shape)
                 2. honeypot field filled → 200, drop silently
                 3. PutItem → DynamoDB table "leads" (on-demand)
                 4. POST Discord webhook → #leads  "📨 [lead-api] new lead (site)"
                 5. 201 {id}
                               │ error → Discord 🔴 (same format as projects/alerting.md)
                               ▼
              GitHub Actions: push main → test → sls deploy (OIDC role, no AWS keys)
                               → discord-alert action on success/failure
```

- **Lead arrives**: valid body → stored → Discord message with name, email, source, the first 300 chars of the message → `201`.
- **Spam**: honeypot field `website` set → `200` with no store and no message, so bots learn nothing. Throttling caps floods. CORS only stops other sites' browsers, not curl, so it is not the protection.
- **Discord down**: the lead is already in DynamoDB, so it is not lost. The handler logs and still returns `201`.
- **Deploy fails**: the existing `a2pr/payemas-tech-projects/.github/actions/discord-alert` step posts to `#alerts`. Nothing new to build.

Reuse for rank 8 and 9:
- Rank 8 posts to the same endpoint with `source: "audit"`. The `source` enum is the only hook needed now.
- Rank 9 copies `serverless.yml`, the CI workflow and the OIDC role, and adds auth (an API key or a JWT authorizer) there. `POST /leads` is public by design, so auth is not built here.

## Who does what
**AI**: code, the spec, the workflow, Notion text. Reviewed as a diff. **Human**: anything that needs an AWS/GitHub login, a secret value, a DNS change, or eyes on Discord.

Order: phase 1 (Human) and phase 2 (AI) in parallel → 3 → 4 → 5.

### Phase 1: Accounts and secrets (Human, ~45 min)
- [ ] **Create a personal Payemas Tech AWS account.** The CLI on this machine runs as IAM user `local-aws-test`, which is probably a work account (2026-12-27), so don't use it. Set up a separate CLI profile (`aws configure --profile payema`) and use `--aws-profile payema` in every deploy command. Rank 9 uses the same account. Why Human: login and billing.
- [ ] **Budget alert**: AWS Billing → Budgets → $5/month, email alert. Why Human: billing console.
- [ ] **Region**: `sa-east-1` (São Paulo, close to clients) or keep `us-east-1` (cheaper, the default). Default in the plan: `sa-east-1`.
- [ ] **Create the GitHub repo** `a2pr/payema-lead-api` (public is fine, no secrets in code).
- [ ] **Secrets**: create a `#leads` channel and its webhook. Run `gh secret set DISCORD_LEADS_WEBHOOK_URL -R a2pr/payema-lead-api` (used by the Lambda) and `gh secret set DISCORD_WEBHOOK_URL` (the `#alerts` webhook, used by the deploy-failure step).
- [ ] **OIDC deploy role**: the AI writes the IAM policy JSON and CLI commands in phase 2. The Human runs them (creates IAM resources in the account) and sets `gh secret set AWS_ROLE_ARN`.

### Phase 2: Code (AI, ~2 h)
- [ ] `openapi.yaml`: one path, `POST /leads`. Body: `name` (1–100), `email` (≤254), `message` (1–2000), `source` (`site` | `audit`), optional `phone`, `website` (honeypot). Responses 201, 400, 429. Why AI: text.
- [ ] `handler.mjs` (~60 lines): validate, honeypot, `PutItem` (AWS SDK v3 is in the Lambda runtime, so there are no dependencies), `fetch` to Discord. The item: `id` (uuid), `createdAt`, the fields, `sourceIp`. Why AI: code.
- [ ] `test.mjs`: one `node --test` file covering valid, missing field, too long, honeypot. Discord and DynamoDB stubbed. Why AI: code.
- [ ] `serverless.yml` (Framework v3, already installed here at 3.31): function, HTTP API with CORS for `https://payemastech.com` + `http://localhost:*`, throttling, DynamoDB table, `DISCORD_LEADS_WEBHOOK_URL` from env at deploy. Why AI: code.
- [ ] `.github/workflows/deploy.yml`: on push to `main` → `node --test` → assume the role via OIDC → `npx serverless@3 deploy` → discord-alert steps. Plus `iam/deploy-role.json` and the commands for phase 1. Why AI: code.

### Phase 3: First deploy and verify (AI runs, Human confirms, ~1 h)
- [ ] Human: approve the first push. The AI pushes. CI deploys.
- [ ] AI: `curl` the endpoint with a valid lead → 201 and the item in DynamoDB (`aws dynamodb scan --max-items 1`). Missing field → 400. Honeypot → 200 with nothing stored. 20 quick requests → some 429.
- [ ] Human: confirm the lead message reached Discord and the deploy message did too.
- [ ] AI: break a test on a branch, merge → deploy fails → Discord 🔴. Revert.

### Phase 4: Hand-off (AI, ~15 min)
- [ ] Add to the rank 6 Notion page (Build company site): "Contact form: `POST <url>/leads` with `source: "site"`, hidden `website` field, show success on 201/200, errors on 400/429", plus a 10-line `fetch` snippet. The form work is done there, not here.
- [ ] Add to the rank 8 Notion page (Free site audit tool): same endpoint, `source: "audit"`.
- [ ] Add to the rank 9 Notion page (Finance API): "Start from a copy of `payema-lead-api` (serverless.yml, deploy.yml, OIDC role). Add an authorizer there."

### Phase 5: Tracking (AI)
- [ ] Notion lead API page: tick tasks, fill Results (URL, repo, monthly cost), link this file.
- [ ] `docs/PRIORITY.md`: real hours for rank 7.

## Known limits
- No CAPTCHA. Honeypot + throttling stop basic bots. Add Cloudflare Turnstile (free, one server-side check) if spam reaches Discord.
- No email to the lead or to Andres. Discord is the inbox. Add SES if leads need a reply-by-email workflow.
- Personal data (LGPD): the form needs a consent line and a privacy note. That lives on the site (rank 6). Leads stay in DynamoDB until deleted by hand. Add a TTL if a retention period is set.
- Default `execute-api` URL. A custom domain `api.payemastech.com` waits until the domain and DNS from rank 6 exist (+30 min, ACM certificate).
