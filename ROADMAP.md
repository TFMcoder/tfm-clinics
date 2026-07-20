# ROADMAP.md — tfm-clinics

One item at a time. Tick only after `python checks.py` is green (and `--launch` where marked).

## Phase 1 — Deploy
- [ ] 1.1 Repo initialized and pushed to GitHub (`tfm-clinics`, public, branch `main`)
- [ ] 1.2 GitHub Pages enabled (branch `main`, root); custom domain picked up from CNAME
- [ ] 1.3 DNS CNAME record added: host `clinics` → `<github-username>.github.io`
- [ ] 1.4 TLS certificate provisioned; "Enforce HTTPS" enabled
- [ ] 1.5 Page verified live on mobile (hero chart animates, mailto button works)

## Phase 2 — Resolve placeholders (human provides both URLs)
- [ ] 2.1 Calendly inline embed inserted (replace PLACEHOLDER block in booking section)
- [ ] 2.2 Hungarian Experiment YouTube link inserted (replace `href="#"` in measurement section)
- [ ] 2.3 `python checks.py --launch` is GREEN  ← gate: outreach email may not reference this page before this line is ticked

## Phase 3 — Post-close collateral (do NOT start before a clinic signs; human gate)
- [ ] 3.1 Patient enrolment page (this repo, e.g. `/enrol.html`) + Stripe payment link
- [ ] 3.2 Front-desk referral flyer (print PDF)
- [ ] 3.3 Clinician one-line referral script

## Explicitly out of scope for this repo
- Anything for the performance-coaching stream (separate repo, separate subdomain)
- Email outreach automation (lives in its own future repo, e.g. `tfm-clinics-outreach`)
