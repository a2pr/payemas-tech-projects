# Alerting for scheduled scripts and deploys (closed 2026-12-27)

Notion: https://app.notion.com/p/442d92dfb629810288e1c69f73ffbb43
Status: **closed 2026-12-27**. The missed-run proof and the exit-code fix moved to the focandonopositivo upgrade (Notion + `docs/PRIORITY.md` rank 1). Phase 6 is still the Human's call.

## Goal
- Every Payema Tech project reports failures to **one Discord channel** (`#alerts`), and each message names the project and the error.
- One reusable interface for shell/cron scripts and one for GitHub deploys, both in this repo. Other projects plug into it and don't copy code.
- Why now: the fnp backup's failure alert (ntfy) was never set up, a cron run missed while the laptop sleeps alerts nobody, and the consultancy hosting and care plan products sell "backup + uptime alerts".
- In scope: the two interfaces plus adopting them in `scripts/fnp-backup.sh`. Out of scope: adopting them in other repos (e.g. portafoliov3 → its round-2 Notion page).

## How everything connects
One channel, one webhook URL. Each source that can fail holds a copy of the URL and posts when something breaks. healthchecks.io is the only part that watches from outside. It covers the case where nothing ran, so nothing could post.

```
                         ┌──────────── Discord #alerts ────────────┐
                         │   one webhook URL, every project posts  │
                         └──────▲──────────────▲──────────────▲────┘
                                │              │              │
             (A) script failed  │   (C) no ping│by 2nd 12:00  │ (B) workflow failed
                                │              │              │
  ┌─────────────────────────────┴──┐   ┌───────┴────────┐   ┌─┴───────────────────────────────┐
  │ Laptop (cron)                  │   │ healthchecks.io│   │ GitHub Actions (any repo)        │
  │ fnp-backup.sh                  │   │ check          │   │ deploy job                       │
  │   source scripts/lib/alert.sh  │──▶│ "fnp-backup"   │   │   ...steps...                    │
  │   error → alert() → Discord    │ok │                │   │   if: failure() →                │
  │   success → hc_ok()  ──────────┼───┘ /fail on error │   │   uses: a2pr/payemas-tech-       │
  │ reads DISCORD_WEBHOOK_URL,     │   └────────────────┘   │   projects/.github/actions/      │
  │       HC_PING_URL from .env    │                        │   discord-alert@main             │
  └────────────────────────────────┘                        │ reads secrets.DISCORD_WEBHOOK_URL│
                                                            └──────────────────────────────────┘
```

- **(A) A script fails.** The ERR trap or `die` calls `alert()`. It logs, posts `🔴 [focandonopositivo] fnp-backup failed` plus the error and the last log lines, and pings healthchecks `/fail`.
- **(B) A GitHub deploy fails.** The `if: failure()` step runs the shared action. It posts `🔴 [<repo>] deploy failed (branch @ sha)` plus the failed step name and a link to the failed job. Optional success step (`status: success`): `🟢 [<repo>] deployed (branch @ sha)` plus the job link.
- **(C) A script never runs** (the laptop was asleep). healthchecks gets no success ping within period + grace and posts to `#alerts` through its Discord integration.
- **Success**: the script calls `hc_ok`. Discord stays quiet.

Where the pieces live:
- `scripts/lib/alert.sh`: the shell interface, sourced by any bash script.
- `.github/actions/discord-alert/action.yml`: the GitHub interface. The repo is public, so other repos use it by path, and a change here reaches all of them.
- Secrets never go in code: `.env` (git-ignored) on the laptop, one repo secret per GitHub repo.

## Plug-in contract (for new projects)
- **Bash/cron script:** set `PROJECT` and `JOB`, run `source <this repo>/scripts/lib/alert.sh`, and call `hc_ok` at the end. Add `DISCORD_WEBHOOK_URL` (and `HC_PING_URL` if it has a healthchecks check) to its `.env`.
- **GitHub repo:** add these as the last steps of the deploy job, then run `gh secret set DISCORD_WEBHOOK_URL -R a2pr/<repo>`. Keep either step or both. The success step goes after the smoke tests, so "deployed" means the deploy was verified.
  ```yaml
        - if: success()
          uses: a2pr/payemas-tech-projects/.github/actions/discord-alert@main
          with:
            webhook: ${{ secrets.DISCORD_WEBHOOK_URL }}
            status: success
        - if: failure()
          uses: a2pr/payemas-tech-projects/.github/actions/discord-alert@main
          with:
            webhook: ${{ secrets.DISCORD_WEBHOOK_URL }}
  ```

## Who does what
**AI**: work that is code, files or Notion text, and that can be reviewed as a diff. **Human**: work that needs a login, a click in a third-party UI, a secret value, or eyes on Discord. The AI has no access to Discord or healthchecks, and webhook URLs are secrets that should not pass through the AI's context.

Order: phase 1 (Human) and phases 2–3 (AI) run in parallel, then 4 needs both, then 5. Phase 6 can happen any time.

### Phase 1: Accounts and secrets (Human, ~15 min)
- [x] **Discord channel.** In the Payema Tech server: `+` next to a category → Text channel → `alerts`. Make it private if clients might join the server later.
- [x] **Webhook.** `#alerts` → ⚙ Edit Channel → Integrations → Webhooks → New Webhook → name it `payemas-alerts` → Copy Webhook URL. Anyone holding the URL can post, so treat it like a password.
- [x] **Quick test** in your own terminal: `curl -F "content=hello from payemas" "<webhook url>"`. The message appears in `#alerts`.
- [x] **healthchecks.io.** Sign up (the free tier has 20 checks). Add Check `fnp-backup`. Schedule: **Cron**, expression `0 12 1 * *` (same as the crontab), time zone `America/Sao_Paulo`, grace **1 day**. With Cron, healthchecks checks the exact day. A Simple period would alert late in short months and reset after manual runs. Copy the ping URL (`https://hc-ping.com/<uuid>`).
- [x] **Connect healthchecks → Discord.** Integrations → Discord → authorize → pick the server and `#alerts`. Check that the integration is on for `fnp-backup`.
- [x] **Save the secrets** in `.env` (git-ignored):
  ```
  DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
  HC_PING_URL=https://hc-ping.com/...
  ```
- [x] Tell the AI "phase 1 done". It checks that both keys exist without printing them: `grep -c '^DISCORD_WEBHOOK_URL=\|^HC_PING_URL=' .env` returns 2.

Done when the test message is in `#alerts`, the check `fnp-backup` exists (status "new") with Discord on, and both keys are in `.env`.

### Phase 2: Shell interface (AI)
- [x] Write `scripts/lib/alert.sh` (see Design). Why AI: pure code, reviewed as a diff.
- [x] Refactor `scripts/fnp-backup.sh`: source the helper, call `hc_ok` on full success, remove ntfy. Also fixed: `DEBUG_MODE=0` in `.env` used to override `DEBUG_MODE=1` from the command line. Checked with `bash -n` and a `DEBUG_MODE=1` run, so no secrets are needed.

### Phase 3: GitHub interface (AI, push needs Human approval)
- [x] Write `.github/actions/discord-alert/action.yml` and `.github/workflows/alert-selftest.yml`. Why AI: code.
- [x] Commit and push to `main`. The AI does it after the Human approves, because pushing publishes to a public repo.
- [x] Human: `gh secret set DISCORD_WEBHOOK_URL -R a2pr/payemas-tech-projects` (pasting a secret).

### Phase 4: Verify (AI runs, Human confirms)
- [x] AI: wrong `DB_PASS` (via a temp `ENV_FILE`, because `.env` overrides the command line) → alert sent. The exit code is **2**, not 1: under `set -e` mysqldump's own code leaks through. Open: make unexpected errors exit 1, so that 2 only means "local only".
- [x] AI: broken `RCLONE_REMOTE` → exit 2, an alert, backup kept locally, Drive untouched. Afterwards a manual success ping reset healthchecks to "up" (a check that is already down does not re-alert).
- [x] AI: a normal run (2026-12-27 14:20) and a `DEBUG_MODE=1` run → no alert.
- [x] AI: `gh workflow run alert-selftest.yml` → the run fails on purpose and the action step runs.
- [x] Human: confirm each message reached `#alerts` with the project name and error, the job link opens the failed job, and healthchecks went down → up. The AI can't see Discord or healthchecks.
- [ ] Human: missed-run proof. The first real window is after the 2027-01-01 run. If no ping arrives, Discord should get the healthchecks alert.

### Phase 5: Tracking (AI)
- [x] Notion alerting page: tick tasks, fill Results, link this file.
- [x] Notion "Update andrespayema.com new repo issues (round 2)" (https://app.notion.com/p/442d92dfb6298178abfec2ac5b28e796): add task "015 deploy notifications: add the discord-alert step to `ci.yml` and the `DISCORD_WEBHOOK_URL` secret", with the snippet above.
- [x] `docs/PRIORITY.md` rank 7 and `projects/upgrade-focandonopositivo.md`: say Discord + healthchecks instead of ntfy/systemd.

### Phase 6: Housekeeping (Human decision)
- [ ] `env--not.md` holds plaintext credentials and is **not** git-ignored. Move them into `.env` or add the file to `.gitignore` before the next commit.

## Design
Message format, shared by both interfaces:
```
🔴 **[<project>] <what failed>** <where: host or branch@sha>
<details: error + log tail / failed step + job link>
```

**`scripts/lib/alert.sh`** (~25 lines, sourced). It takes `log`, `alert`, `die` and the ERR trap out of `fnp-backup.sh` (lines 11–19). The caller sets `PROJECT`, `JOB` and `LOG_FILE`.
- `alert "msg"`: logs it, then, unless `DEBUG_MODE=1`, posts to Discord with `curl -s -m 10 -F "content=<text>"`. The text holds the host and the last 10 log lines, cut to 1900 chars. Multipart avoids JSON escaping and jq. It also pings `$HC_PING_URL/fail` when that is set.
- `die "msg"`: alert, then exit 1. `hc_ok`: success ping. `trap 'alert "unexpected error at line $LINENO (exit $?)"' ERR`.

**`.github/actions/discord-alert/action.yml`** (composite, read the file for the code). Inputs: `webhook` (required), `status` (`failure` by default, or `success`), `project` (default: repo name), `message` (default: "deploy failed" / "deployed"), `token` (default: `github.token`). The messages look like this:
```
🔴 **[portafoliov3] deploy failed** (main @ <sha>, by a2pr)
Failed step: Upload, back up, extract
Job: https://github.com/a2pr/portafoliov3/actions/runs/<run>/job/<job>

🟢 **[portafoliov3] deployed** (main @ <sha>, by a2pr)
Job: https://github.com/a2pr/portafoliov3/actions/runs/<run>/job/<job>
```
- The job link and the failed step come from the jobs API (`/actions/runs/<id>/attempts/<n>/jobs`). It picks the job on the current runner (`$RUNNER_NAME`), so jobs and matrix jobs that run in parallel get the right link. If the lookup fails, the message has the run link and `?` instead.
- This needs `actions: read`. The default token has it. A workflow that sets its own `permissions:` block must add `actions: read`.
- Inputs go through `env`. The commit message is left out because it is untrusted input.

**Known limits**
- A missing `.env` can't reach Discord, because the URL lives there. healthchecks catches it as a missed ping.
- healthchecks detects a missed run but doesn't re-run it. A systemd timer with `Persistent=true` would, if missed months become a problem.
- One channel for everything. Split out `#deploys` if the noise grows.

## Results
- Channel: Discord `#alerts`
- Shell interface: `scripts/lib/alert.sh`
- GitHub interface: `.github/actions/discord-alert`
- Missed-run detection: healthchecks.io
- Using it: fnp-backup
