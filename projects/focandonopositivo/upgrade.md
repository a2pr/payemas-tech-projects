# Upgrade focandonopositivo.com.br

Notion: https://app.notion.com/p/441d92dfb62981d18990ccec95136996

Status: **closed 2027-01-01.** First cron run verified (log + Drive), healthchecks up, ERR trap in `scripts/lib/alert.sh` exits 1. Commits 6948af4, 9a828d5 + the uncommitted alert.sh change. Results in Notion. Left for the human: `.env` RETENTION=6 and BACKUP_DIR out of the project root.

## Status (2026-12-25)
- [x] Manual backup taken and validated.
- [x] Monthly backup automated and tested end to end (details below).
- [x] Restore test: **skipped by decision**. The dump is checked by footer, table count and `gzip -t` instead.
- [ ] Open: set `RETENTION=6` in `.env` (it is `2`, so Drive keeps only 2 backups) and move `BACKUP_DIR` out of the project root.
- Failure alerts: done 2026-12-27 via `scripts/lib/alert.sh` (Discord `#alerts` + healthchecks.io heartbeat). See `projects/alerting.md`.
- Files backup (`wp-content`): moved to the migration project (rank 13). Connecting to the server is costly, so it is done once, with the inventory.
- [x] Verify the first scheduled run on 2027-01-01 (log and Drive folder). Done 2027-01-01: 136 s, 26 tables, drive=ok.
- [x] SEO audit (2026-12-26): **59/100** overall (metadata 62, functionality 69, Lighthouse mobile perf 46). Report: `projects/focandonopositivo/seo-audit-2026-12-26.md`.
- Moved out (Notion Todo, `docs/PRIORITY.md`), moved after the 2-month window on 2026-12-27 (no time constraint, current work is enough for now):
  - Rank 13: "PHP upgrade and migration to GCP or AWS". One project, because PHP is upgraded on the new server rather than in place. Aim: minimal maintenance. Remaining plan items 3-5 below now belong there.
  - Ranks 14-16, after the migration: SEO metadata fixes, security and functionality fixes, performance (Core Web Vitals).
- Follow-up project: "Alerting for scheduled scripts" (`projects/alerting.md`), done 2026-12-27. Moved back here: the healthchecks missed-run check after the 2027-01-01 run, and making unexpected errors exit 1 (the ERR trap in `scripts/lib/alert.sh`).

## Dump validation
- `Hostgator-2026_12_25_20_03_19-dump.sql` (62 MB): **truncated**, no `Dump completed` footer, 14 of 26 tables. Discard.
- `Hostgator-2026_12_25_20_05_01-dump.sql` (102 MB): **complete**, 26 tables, MySQL 5.7.44, DB `a2payema_fnp_wp`, prefix `wpnc_`. All tables are InnoDB.
- Content: 335 published posts, 1 page, 3501 revisions, 2851 attachments, 5497 comments, 4 users.
- Site: theme `foodica`, pt_BR, permalinks `/%postname%/`, `blog_public=1`.
- Active plugins: add-to-any, elementor, google-site-kit, gtranslate, iq-block-country, jetpack, really-simple-ssl, stops-core-theme-and-plugin-updates (updates **disabled**), wordpress-seo.

## Monthly backup (built)
- Script: `scripts/fnp-backup.sh`. Config: `.env` (gitignored, template in `.env.example`).
- Flow (7 steps, each logged with elapsed time to `fnp-backup.log`): config check, `mysqldump --single-transaction` (read-only), footer + table-count check, gzip to `.partial` then `gzip -t` then rename, upload, prune remote, prune local.
- Safety: `.env` or credentials missing, or `mysqldump` missing, logs, notifies and stops before touching anything. Temp files are removed on exit, and a crash never leaves a file that looks like a good backup. Pruning only runs after a verified upload.
- Drive fallback: if the upload fails or `rclone` is missing, the backup stays in `BACKUP_DIR`, an alert is sent, remote prune is skipped and the script exits 2. The upload copies the whole local folder, so the next successful run also uploads the backlog. Exit 1 means no backup was made.
- `DEBUG_MODE=1` saves into the project root and skips upload, prune and alerts.
- Result of the real run: 119 s, 89 MB dump, 7.2 MB gz, 26 tables, `drive=ok`. Drive folder `fnp-backups` holds the two newest `.sql.gz` files plus `.sha256` (the checksum is optional; `gzip -t` and rclone's own check cover most of it).
- Schedule: cron `0 12 1 * *` (12:00 on the 1st). First scheduled run: 2027-01-01. cron does **not** catch up if the machine is asleep or off. healthchecks.io (Cron check, 1 day grace) now alerts in Discord when no success ping arrives. It detects, but does not re-run, so after an alert run the script by hand.
- Drive-down fallback tested 2026-12-27: exit 2, alert, backup kept locally. Not tested yet: a cron-triggered run.

## Google Drive / rclone setup (what worked)
- rclone remote name: `fpn_backup` (note the spelling), scope `drive.file`, folder `fnp-backups`. `.env`: `RCLONE_REMOTE=fpn_backup:fnp-backups`.
- Own OAuth client in Google Cloud project `payemas-tech`: Google Auth Platform, user data, **Desktop app**, scope `drive.file` (non-sensitive, no verification).
- Gotchas hit: Testing mode blocks sign-in (403) and expires the token after 7 days, so the app was **published**. Publishing an external app requires an app name, support email, **homepage URL and privacy policy URL** (used `https://www.focandonopositivo.com.br/` and `/politica-de-privacidade/`). A wrong client secret gives `invalid_client`; fixed by re-entering it. Publishing is free.
- `~/.config/rclone/rclone.conf` is `600`. Never commit it.

## Remaining plan
1. **Files backup**: `wp-content` (2851 attachments, theme, plugins) via cPanel/SSH `tar` into the same Drive folder. Needs SSH or cPanel access.
2. **SEO audit**: Lighthouse/PageSpeed on home + 2 posts; Yoast sitemap, robots.txt, canonical, schema, https redirect (Really Simple SSL), gtranslate duplicate URLs, Search Console via Site Kit. Cleanup candidates: 3501 revisions, 5497 comments (verify spam), Elementor weight. Record the Lighthouse score.
3. **PHP upgrade plan**: current PHP from cPanel MultiPHP; extensions inventory; staging copy; PHPCompatibilityWP scan on `foodica` + plugins; test 8.2/8.3; cutover; rollback = switch MultiPHP back. Decide on re-enabling updates. Record the PHP version.
4. **Hosting options**: (a) managed WP host, (b) small VPS + Cloudflare, (c) stay on HostGator with newer PHP. Criteria: cost, backups, SSL, email, downtime, effort, as a comparison table.
5. **Pick host + migration steps**: lower DNS TTL, final dump + files, import, search-replace, test via hosts file, DNS cutover, keep the old host ~2 weeks.

## Local clutter to clean
- The truncated `Hostgator-…20_03_19-dump.sql` and the debug `fnp-*.sql.gz` files in the project root (all gitignored). The second `Hostgator-…20_05_01` dump is redundant once the Drive backups are trusted.

## Open question
- SSH/cPanel access available for the files backup and the PHP version?
