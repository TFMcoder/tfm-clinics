# RUNBOOK.md — tfm-clinics

## Deploy
Push to `main`. GitHub Pages redeploys automatically (usually < 2 min). No build step.

## Verify after every deploy
1. `python checks.py` locally before pushing (baseline must be GREEN).
2. Open https://clinics.truefocusmind.ca — hard refresh.
3. Mobile check: hero chart renders/animates, mailto button opens, economics table readable.

## Rollback
`git revert <bad-commit>` and push. Never force-push main. A production defect that reached the page becomes a new check in `checks.py` before the incident is closed (DEV_TEMPLATE P7).

## DNS (one-time, recorded for recovery)
- Registrar record: CNAME, host `clinics`, value `<github-username>.github.io`
- GitHub Pages: repo Settings → Pages → branch `main`, root; custom domain auto-filled from CNAME file; "Enforce HTTPS" on after cert provisions (can take up to ~1 hour).

## Known failure modes
- **Page shows 404 after DNS change:** cert/domain still provisioning; wait, don't re-save settings repeatedly.
- **"Not secure" warning:** Enforce HTTPS not yet ticked or cert pending. Do not send outreach traffic in this state (D6).
- **CNAME file deleted by an editor:** Pages drops the custom domain. checks.py catches this locally; restore the file and push.
