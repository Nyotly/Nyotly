# NYOTLY — Development Workflow

As practised up to 4 Dec 2026 (REPO and session history). Inspection-only document. Nothing was run to produce it except read-only checks.

## 1. Start
1. Open a cloud Claude Code session with the `Nyotly/nyotly` repository attached. The GitHub account linked to the session must have write access.
2. Check out the development branch (currently `claude/modest-ptolemy-db46vd`) from `main`.
3. Run `npm ci`. Chromium and Playwright are pre-installed in cloud sessions for screenshots.

## 2. Make changes
- **Pages and styles:** edit `public/*.html`, `public/*.css` and `public/js/*.js`. There is no framework.
- **Worker and API:** edit `src/*.ts`.
- **Effects:** sources are in `src/client/`, bundled into the gitignored `public/js/dist/`.
- **A new invitation design:**
  1. Add `public/engine/templates/<id>/config.js` and `theme.css`.
  2. Register it in `public/engine/templates/registry.js`.
  3. Add artwork under `public/library/<collection>/`.
  4. Make the catalogue cover `public/img/designs/<name>.webp` and `-400.webp` (800×1000).
  5. Make the phone shots with `node scripts/art/phone-shots.cjs <id>`.
  6. Write a migration that inserts the `templates` row, plus `template_occasions`.
  7. Publish only after the owner says **"Make it live"**.
- **Database:** add a new timestamped file in `supabase/migrations/`. Never edit applied migrations.

## 3. Local testing
1. Run `npm run build`, which runs the esbuild bundles.
2. Create a gitignored `.dev.vars` with `SUPABASE_SECRET_KEY` and `RATE_SALT`. It was generated temporarily from the Management API and **deleted before every commit**.
3. Run `npx wrangler dev --port 8787 --ip 127.0.0.1 --host localhost`. Local dev talks to the **production** Supabase project; there is no staging database.
4. Check the pages with Playwright screenshots at 360, 375, 390 and 430 px, a tablet and 1440×900. Confirm there is no horizontal overflow (`scrollWidth - innerWidth = 0`) and no console errors.
5. Run `npm run typecheck`, which is `tsc --noEmit`.

There is no automated test suite, linting or visual regression in CI.

## 4. Build
CI runs `npm ci`, then `npx tsc --noEmit`, then `npm run build`, then `npx wrangler deploy`. Wrangler bundles `src/worker.ts` and uploads `public/` as static assets.

## 5. Commit
- One descriptive message per change, in plain English.
- Never commit `.dev.vars`, secrets or the `brand/` files.

## 6. Reach GitHub
1. `git push -u origin <dev-branch>`
2. `git checkout main && git merge --ff-only <dev-branch>`
3. `git push origin main`
4. `git checkout <dev-branch>`

There is no PR review step today.

## 7. Deploy
Push to `main` triggers `.github/workflows/deploy.yml`, "Deploy to Cloudflare". Deploys usually take a few minutes.

**Database migrations are NOT applied by CI.** They have been applied manually through the Supabase Management API SQL endpoint, before or alongside the code deploy.

## 8. Investigate failures
- **GitHub Actions run logs:** the repository's Actions tab, or `gh api repos/Nyotly/Nyotly/actions/runs?head_sha=<sha>`.
  - The typecheck step fails first on TypeScript errors.
  - The deploy step fails on Cloudflare token problems.
- **Runtime:** Cloudflare dashboard → Workers → `nyotly` → Logs (observability enabled), or `wrangler tail` with Cloudflare access.
- **Database:** Supabase dashboard → Logs, plus the `admin_audit_log` table.

## 9. Roll back
- **Code:**
  - `git revert <sha>` on `main`, then push. CI redeploys the previous behaviour.
  - Or, faster, Cloudflare dashboard → Workers → `nyotly` → Deployments → roll back to a previous version. This needs dashboard access.
- **Design publishing:** set `templates.status` back to draft. Do not delete rows.
- **Database:** write a new forward migration that reverses the change. Supabase Free plan backups are limited; check the plan before relying on them.

## 10. Approvals

| Action | Owner approval needed? |
|---|---|
| Routine code changes, build, test, deploy | No (standing approval). Report results with screenshots. |
| Publishing a new invitation design | **Yes: "Make it live"** |
| Anything that may cost money (plans, add-ons, paid APIs) | **Yes**, with the expected cost explained first |
| Security changes (2-step sign-in, keys, roles) | Yes |
| Reactivating or deleting products | Yes (never without the owner) |
| Changing the hosting architecture | Not allowed |
| Editing `brand/` | Not allowed |
| Secrets | The owner sets them in the dashboards. Never paste them in chat. |
