# Payemas Tech

This project is the central point to handle projects for payemas tech. As such we need to understand challenges and ways
to solve them as efficient as possible

## Projects

Projects will be create as pages in https://app.notion.com/p/Things-to-do-Payema-Tech-s-3f9d92dfb629803ca9eed1ae68d34146
notion is our place for saving information.
Each project will have a set of task, goals and results that we will need to achieve. Some of them might not.

## Notion

Projects are store in notion. In order to connect with notion the order will be MCP>API key> browser. If not available
request for access

- Payema Tech workspace = `notion-payema` MCP server (other workspaces use other server names)
- Link pages with `<mention url="..."/>`, not `<mention-page>` (legacy, auto-converted with a warning)
- In `update_content` old_str, write inline code as `<code>x</code>` (Notion stores it that way, not as backticks)
- Notion auto-links bare domains in written text (`.com.br` → http://com.br); escaping doesn't stop it. Link
  domains explicitly with https, or ask the user to remove the link in the UI (Ctrl+K)
- Images: `notion-create-file-upload` → `curl -X POST <upload_url> -H 'authorization: …' -F file=@x.png` →
  `<image source="file-upload://<id>">caption</image>` in `update_content`

## Plans

- Every plan should be created in phases if work is big enough to be divided.
- if it connects to other projects a diagram of how they connect should be included
- Brief description on plan at the top of plan
- Subagents that draft material write new dated files only; the main session edits the plan files and Notion
- Grill decisions: write to files only after the user confirms the summary; record them in the file's "Decided" section
  and strike the answered open questions in every file that asks the same thing

## Layout

- `docs/PRIORITY.md` - ranked work order; check it first and update it when a project closes
- `projects/<project>/*.md` - per-project plans, kept in sync with their Notion pages
- `scripts/` - backup and automation scripts (`fnp-backup.sh`, shared helpers in `lib/`)
- A skill's own helper scripts live in its folder (`.claude/skills/<name>/`), not in `scripts/`
- Project repos live at `~/Documents/Personal/<repo>` (GitHub `a2pr/<repo>`); repo design notes in `design/*.md` hold
  results
- `content/YYYY-MM-DD.md` - one file per day: work summaries + post ideas from `/log-work` (mirrored to the private Notion page "Content ideas
  2027"); not a project
- Drafting a post: write it into the idea page body in Notion and set Status Idea → Drafted → Posted; the user
  pastes the Post link. Re-fetch the page before editing: the user edits the draft in Notion
- Contracts live in `projects/payema-tech/contracts/`; idea "Source" fields may still cite the old flat path
- PDFs in `projects/`: extract with `pdftotext -layout <file> -` (Read returns no text for them)

## Consultancy outreach

- `/audit-pass` (start of week): AI audits 4 tracker leads with a site, marks 4 without; results in the Outreach
  tracker's Audit field + Check-in view. Rules: `projects/payema-tech/audit-checklist.md`
- Lead check-in pages: ticked = PASS, unticked = FAIL with the reason in brackets, "not available" = doesn't exist.
  Check-in time goes in **Audit min**; **Hours** is billable work at handover
- Social link alive? Instagram always answers 200: a dead profile has `PolarisErrorRoot`, a live one an og:title with
  `(@handle)`. Facebook/TikTok look the same live or dead, so a person taps them
- WebSearch is not Google (US-only): audit check 9 (top 3 on Google) stays manual; use it only as a hint
- PageSpeed API key: `PAGE_SPEED_INSIGHT_API_KEY` in the repo-root `.env` (gitignored); the keyless quota is usually
  exhausted ("Quota exceeded")
- Domain free? `curl -s -o /dev/null -w '%{http_code}' https://rdap.registro.br/domain/<name>.com.br` (`.com`:
  rdap.verisign.com/com/v1/domain/<name>); 404 = unregistered
- Public score claims quote PageSpeed Insights (API or pagespeed.web.dev), never local Lighthouse: local runs
  read higher (wedance: 99–100 local vs 96 PSI)
- Phone screenshot: `google-chrome --headless=new --hide-scrollbars --force-device-scale-factor=2
  --window-size=390,844 --virtual-time-budget=8000 --screenshot=<out>.png <url>`

## Money

- Rates and prices are gross: the 30% tax (until the accountant confirms) comes out of them, never added on top

## Closing a project

- Use `/close-project <rank or name>` (`.claude/skills/close-project/SKILL.md`): verify read-only, then update
  PRIORITY.md, the project file and Notion
- Notion markdown: escape HTML-like text (`\<main>`)

## Git

- Commits/push are human-only. Don't commit or offer to; list the changed files instead

### Finish session

This only applies to sessions run in this project, not other projects so far
Before finishing session run /claude-md-management:revise-claude-md so we can update this file with learning from
session.
Then run `/log-work` to record the session and turn it into LinkedIn (EN) / Instagram (PT) post ideas.
Session can be done after 10 prompts, request to run command at that point, after 15 prompts suggest to finish session
