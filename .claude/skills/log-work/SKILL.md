---
name: log-work
description: Record the session's work as a short summary and turn it into LinkedIn (EN) and Instagram (PT) post ideas for Payema Tech, saved to content/ and the Notion "Content ideas 2027" database. Use when the user says "/log-work", "log this work", "post ideas from this session", or at session finish right after /claude-md-management:revise-claude-md.
argument-hint: [optional focus, e.g. "only the GBP setup"]
---

# Log work → post ideas

Store: local `content/YYYY-MM-DD.md`, one file per day named by today's date (source, append) + Notion database "Ideas" on the private page "Content ideas 2027" (https://app.notion.com/p/447d92dfb62981c084eaf75b494b5cd8), data source `collection://447d92df-b629-81b6-9f92-000bbe5917d3`, workspace `notion-payema`.

## 1. Summarise the session
- From this conversation (and `git status` / `git diff --stat` for changed files): what was done, decided, measured or learned. 3–6 bullets, plain English, with file paths.
- With an argument, only cover that part.
- Nothing worth posting (only admin or tiny fixes): say so, log the summary only, skip steps 2–4.

## 2. Pick 1–3 post ideas
Good sources: a before/after number, a decision with a clear why, a mistake and its fix, a how-to a small business can use, a behind-the-scenes look at running the agency.
For each idea fill the database fields:
- **Idea** (title, EN, ≤ 80 chars), **Pillar** (Real case / Behind the scenes / Tech tip / Numbers / Lesson / Offer), **Product** it supports (Site, Audit + fixes, Hosting, Care plan, Local SEO, Event sites, None)
- **Platform:** LinkedIn when it speaks to tech or business peers; Instagram when a Curitiba small-business owner would care. Both if it works for both
- **Hook LinkedIn (EN)** and/or **Hook Instagram (PT)**: one opening line each, in the matching language. Instagram PT is plain, no jargon (same tone as `projects/payema-tech/one-page-offer.md`)
- **Key points:** 3 bullets the post would cover. Ideas and hooks only, never a full draft
- **Source:** project/file. **Proof:** the exact numbers or screenshots and where they live
- **Logged:** today. Status stays `Idea`; Planned stays empty

## 3. Rules (check every idea)
- Only numbers that exist in the repo or were measured this session. Public score claims quote PageSpeed Insights, not local Lighthouse.
- No client or lead names without written permission (focandonopositivo stays unnamed; wedance.live may be named). No personal data, tracker rows, keys, tokens, prices of a specific client.
- Skip a duplicate: query the data source for a similar Idea title or the same Source + Pillar first.

## 4. Save
- Append to today's `content/YYYY-MM-DD.md` (check the date first; a new day always means a new file, never an older day's file): `## YYYY-MM-DD` (a later session that day: `## YYYY-MM-DD (session N)`) + the summary bullets + the ideas as `- [Pillar] Idea — LinkedIn: … / Instagram: …`.
- Create the Notion rows in one `notion-create-pages` call (parent data source above).
- Report: the summary, the ideas (one line each) and the Notion links. Don't commit.
