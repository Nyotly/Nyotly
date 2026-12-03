# NYOTLY Command Centre (/admin)

Phase 1 — foundation. Proposal and later phases: the "NYOTLY Command Centre — Audit & Proposal" doc.

## Sign-in
1. **Login ID + password** → `POST /api/admin/signin` (Worker). The Worker finds the admin's email from
   `admin_users.login_id`, asks Supabase Auth for a session, and returns it. 5 tries per 15 minutes per
   network and per login ID (fails closed). Every attempt is written to `admin_audit_log` with approximate
   country/region from Cloudflare — never the IP, never the password.
2. **Authenticator code** (TOTP, Supabase MFA) → the session becomes `aal2`.
3. **Backup:** email sign-in link → the same authenticator code.
4. **First time:** email link → scan QR in an authenticator app → choose login ID + password.
5. Sessions end after 12 hours (enforced in the page) and the database refuses any token that is not `aal2`.

Lost phone: Supabase dashboard → Authentication → Users → the admin → remove the MFA factor → sign in with the
email link and set it up again.

## Permissions (database)
- `is_admin()` = listed in `admin_users` **and** JWT `aal = aal2`. Every catalogue write policy uses it.
- `has_admin_role(text[])` for role-specific screens. Roles: owner, admin, analyst (numbers only), support.
- `admin_overview()` returns counts only, admins only. `set_my_login_id()`, `record_admin_signin()` likewise.
- `admin_audit_log`: readable by owner/admin; rows written only by triggers, these functions, or the Worker.
  Triggers log every admin change to products, templates, occasions, categories, traditions, links,
  invitations and admin_users (table, row, changed fields).

## Front end
- `public/admin.html`, `public/admin.css` (midnight ink design, mobile dock < 720px, icon rail 720–1099px,
  full sidebar ≥ 1100px), `public/js/admin.js` (shell, routing `#section/sub`, boot).
- `public/js/admin/core.js` (session, API, toasts, count-up), `auth.js` (sign-in screens), `overview.js`,
  `settings.js`, `catalogue.js` (the original catalogue tools, unchanged in behaviour).
- Sections for later phases show what will appear and the phase — never sample numbers.
