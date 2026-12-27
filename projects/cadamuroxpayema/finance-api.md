# Finance API for Cadamuro (rank 9)

Notion: [Finance API service for Cadamuro](https://app.notion.com/p/441d92dfb62981e19b14f39d3d907b93)
Consumer: [Upgrade cadamuroxpayema.com.br](https://app.notion.com/p/441d92dfb6298182a621d9e3890e9711) (rank 10, hidden finance pages)
Estimate: about 11–12 h, weeks 6–7 (was 10 h, see Decisions). Depends on L2 (Lambda video) and the rank 7 lead API stack.

## Decisions (2026-12-27)

- **Data:** monthly income and expenses kept in an Excel spreadsheet. You import it every 2 weeks.
- **Users:** a personal project with one user, so one passphrase is enough. No users table.
- **Writes:** the pages are read-only (rank 10), so the API only serves reads. Data comes in through the import script. POST/PUT/DELETE are dropped, which saves about 1 h and pays for part of the import.
- **AWS:** the account the CLI uses is probably a work account, so this runs in the new personal account that rank 7 creates.

## How it connects

```
Excel (.xlsx, every 2 weeks)
  └─ npm run import file.xlsx (your machine, personal AWS creds) ──▶ DynamoDB table (transactions)
                                                                          ▲
cadamuroxpayema.com.br (Vue SPA, Firebase Hosting)                        │ read only
  /finance/login ──POST /auth/login {passphrase}──▶ API Gateway (HTTP API) │
                 ◀── {token, expiresAt} ──────────        │  throttling = rate limit
  /finance/*     ──GET + Authorization: Bearer ────▶      ▼               │
                                                     Lambda (one handler) ┘
```

- **Import flow:** the script reads the spreadsheet, finds every month present in the file, deletes that month's rows in DynamoDB, and writes the file's rows. Running it twice on the same file gives the same result, so the import every 2 weeks never makes duplicates. It prints the rows and totals per month so you can check them against Excel.
- **Login flow:** the page sends the shared passphrase once. The Lambda compares it with a hash stored in SSM/Secrets Manager and returns a signed token (HS256 JWT, 12 h). The page keeps it in `sessionStorage`.
- **Data flow:** every other call sends the token. The Lambda checks it, then reads DynamoDB. CORS allows only `https://cadamuroxpayema.com.br` (plus `http://localhost:5173` in the dev stage).
- **What comes from rank 7:** the same IaC tool, stage layout (dev/prod), CI deploy workflow, input validation approach, and alerting hook from `projects/alerting.md`. Auth is new. The lead API is a public form, so there is nothing to reuse there.
- **What this repo owns:** the API and its contract (below). Building the pages and wiring them up is rank 10 and goes on the cadamuroxpayema Notion page.

## API contract (what rank 10 builds against)

Base URL: `https://<api-id>.execute-api.<region>.amazonaws.com` (custom domain optional, see open questions). JSON only. Money is stored and sent as **integer cents in BRL**. Dates are `YYYY-MM-DD`.

| Method | Path | Auth | Body / query | Response |
|---|---|---|---|---|
| POST | `/auth/login` | none | `{ "passphrase": string }` | `200 { token, expiresAt }` · `401` · `429` |
| GET | `/transactions` | Bearer | `?from=YYYY-MM-DD&to=YYYY-MM-DD&category=` (all optional; default current month) | `200 { items: Transaction[] }` |
| GET | `/summary` | Bearer | `?month=YYYY-MM` | `200 { month, incomeCents, expenseCents, balanceCents, byCategory: { [category]: cents } }` |

```ts
type Transaction = {
  id: string
  date: string            // YYYY-MM-DD
  type: 'income' | 'expense'
  amountCents: number     // positive integer
  category: string        // from the spreadsheet, max 40 chars
  description?: string    // max 200 chars
  importedAt: string
}
```

Errors always look like `{ "error": "message", "fields"?: { [field]: "message" } }`. A `401` on any Bearer route means the page goes back to `/finance/login`.

The spreadsheet columns map onto `Transaction` in the import script. Confirm the mapping against a real sample in Phase 1.

## Phase 1 — Decide and set up (1.5 h)

| Task | Owner | Why |
|---|---|---|
| Share a sample of the spreadsheet (fake numbers are fine) and decide where the code lives (open question 1) | Human | The import mapping depends on the real columns and the layout (one sheet per month or one long sheet). |
| Freeze the contract above (edit this file) | Human | Rank 10 builds against it, so it has to be your call. |
| Scaffold the service from the rank 7 lead API template (IaC, dev/prod stages, CI) | AI | Copying an existing pattern is mechanical. |
| Create the passphrase and token-signing secret in SSM/Secrets Manager | Human | Secrets stay out of the AI session and out of git. |

## Phase 2 — Build (5 h)

| Task | Owner | Why |
|---|---|---|
| DynamoDB table: PK `TX`, SK `<date>#<id>` so a date range is one Query | AI | Small, well-known pattern. |
| `/auth/login`: constant-time hash compare, issue JWT, API Gateway throttling (e.g. 5 req/s burst 10 on login) | AI | Standard code, but see the review task below. |
| Token check on all other routes, CORS locked to the Cadamuro origin | AI | Standard code. |
| `GET /transactions` and `/summary` with query validation at the boundary | AI | Straightforward handler code. |
| Review the auth code and the IAM policy (the Lambda can only read its table and its secret) | Human | Security path for real money data. A human signs off. |

## Phase 2b — Import script (2.5 h)

| Task | Owner | Why |
|---|---|---|
| `scripts/import.js`: read the .xlsx with SheetJS, map the columns to `Transaction`, validate each row (date, amount, type), and stop with the row number on a bad row | AI | Parsing and validation, specified by the Phase 1 sample. |
| Replace month by month: delete that month's rows, then batch-write the file's rows. Print rows and totals per month | AI | This is what makes the import safe to rerun every 2 weeks. |
| Run the first import and compare the printed totals with Excel | Human | Only you know the numbers are right. |
| Add a recurring reminder every 2 weeks: "export and run the import" | Human | Your calendar. |

## Phase 3 — Test, document, deploy (3.5 h)

| Task | Owner | Why |
|---|---|---|
| One test file: login ok/bad, missing/expired token → 401, validation → 400, summary math, the import's column mapping, and that a rerun of the same file leaves the row count unchanged | AI | The checks that fail if auth, money logic or the import breaks. |
| Short API doc: this contract table plus curl examples, in the API repo README | AI | Rank 10 and future-you need it. |
| Deploy dev, smoke test with curl from localhost origin, then deploy prod | Human | You run deploys and hold the AWS credentials. |
| Check CORS from a non-Cadamuro origin is rejected | Human | Quick manual check in the browser. |
| Fill the Notion "Results" (API URL, auth method) | Human | Notion is edited by you. |

## Goes to other Notion pages, not this plan

- **cadamuroxpayema page (rank 10):** login page, token in `sessionStorage`, redirect on 401, pages that call `/transactions` and `/summary`, `VITE_FINANCE_API_URL` env var, noindex and no links. This also covers the Notion task "Connect to the Cadamuro finance pages".

## Done when

- Prod API answers the contract above. Login is rate limited, CORS allows only the Cadamuro origin.
- Tests pass in CI. README has the contract and curl examples.
- Notion Results filled: API URL, auth method.

## Open questions

1. **Where does the code live?** New repo (e.g. `cadamuro-finance-api`), or a second service next to the rank 7 lead API repo?
2. **Custom domain** (`api.cadamuroxpayema.com.br`)? Optional. It needs DNS access and an ACM cert, about 1 h.
3. Rank 7 (`projects/payema-tech/lead-api.md`) uses AWS Lambda + API Gateway + DynamoDB, which matches this plan.
