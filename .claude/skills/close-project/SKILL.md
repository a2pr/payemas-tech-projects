---
name: close-project
description: Verify a finished Payema Tech project and close it in docs/PRIORITY.md, projects/<project>/*.md and its Notion page. Use when the user says "close", "verify and close", or "mark done" for a rank or project.
argument-hint: <rank number or project name> [design doc URL]
---

# Close a project

Argument: a rank from `docs/PRIORITY.md` or a project name. It can also include a design doc URL.

## 1. Gather
- Find the row in `docs/PRIORITY.md`, then the matching `projects/<project>/*.md`. That file's header has the Notion URL and the repo path.
- Read the repo's design note (`design/*.md` in `~/Documents/Personal/<repo>`, or `gh api repos/a2pr/<repo>/contents/<path> --jq .content | base64 -d`). It has the results, Lighthouse scores and findings.
- Fetch the Notion page (MCP first, then the API key, then the browser).
- Run `gh issue list -R a2pr/<repo> --state all`. Close a GitHub issue only if it belongs to this work and the user asked for it.

## 2. Verify (read-only)
- In the repo, check `git status -s` (it should be clean) and `git log --oneline -3` (the commits should match the design note). Run the checks it has, such as `npm run type-check`, `lint`, `test:unit` and `npm audit --omit=dev`.
- On prod, use `curl -sI` on the main paths, the bad-path behaviour, `robots.txt` and the headers. Compare against the design note (for example, the same bundle hash).
- Never deploy, commit, push or run firebase/hosting commands.
- If a check fails, stop and report it. Don't close the project.

## 3. Close
- **Notion:** tick the tasks that are done. Leave out-of-scope tasks unticked and add "moved to rank N". Fill in "Results" with the closed date and commits, a link to the design doc, the live URL, metrics and open findings. Escape HTML-like text (`\<main>`). Use `update_content`, not `replace_content`.
- **Notion parent page:** on "Things to do Payema Tech's", move the project's `<page>` block from `## Todo` (or `## Progress`) to the top of `## Done`. Do it in one `update_content` call: remove the block and re-add it under `## Done`. If unticked tasks moved to another rank and that rank has no Todo page yet, create one under `## Todo` and link it from those tasks.
- **`docs/PRIORITY.md`:** remove the row from its table. Add a row to **Done** with the date, the project file and a short result. Update the total hours left and the buffer, and set `Date:` to today.
- **`projects/<project>/*.md`:** set the `Status:` line to `**closed YYYY-MM-DD.**`, with the commits, where the results live, and anything left for the human (for example, a real-phone check).

## 4. Report
- List what you verified, what you updated (Notion link) and what's left for the human.
- List the changed files for the human to commit. Don't commit or offer to.
