# CLAUDE.md — tfm-clinics

**Project:** B2B landing page + funnel collateral for the TrueFocus Mind physio clinic partner program.
**Deploy target:** `clinics.truefocusmind.ca` via GitHub Pages (branch `main`, root).
**Stack:** Static HTML, single file, no build step, no framework. Keep it that way unless DECISIONS.md records otherwise.
**Methodology:** DEV_TEMPLATE v1.2 applies (Ben's canonical methodology doc, in Google Drive). This file carries only the per-project config the template says to read.

## Hard boundary — stream separation
This repo is the **rehab/clinics stream only**. It must never:
- import copy, assets, styling, or positioning from the performance-coaching stream (coach.truefocusmind.ca or its repo);
- link to the coach page, or be linked from it, without an explicit human decision recorded in DECISIONS.md;
- reuse the performance repo for any clinics content, or vice versa.
The two audiences (clinic owners vs. performance clients) must never see each other's funnel. If a task seems to require crossing this boundary, stop and ask.

## Governed files (PreToolUse-protected; edit only with explicit approval)
CLAUDE.md, DECISIONS.md, SECURITY.md, ROADMAP.md, RUNBOOK.md, CNAME, checks.py

## Copy rules (locked — see DECISIONS.md D3, D4)
- Evidence claims in index.html are deliberately conservative (small pain effect / low-quality evidence; stronger psychological findings). **Never strengthen these claims.** Softening or clarifying is fine; inflating is not.
- Published economics: $249 program fee, +$99 Creyos add-on, 30% clinic share. Changing any number is a human gate.
- Contact address is ben@truefocusmind.ca. Cold outreach never sends *from* this address (see SECURITY.md).

## Build / test commands (test-runner reads these)
- All checks: `python checks.py`
- Launch gate (placeholders must be resolved): `python checks.py --launch`
A green `python checks.py` is required before any "done". `--launch` must be green before the page is referenced in outreach email.

## Current known-open items
Two placeholders in index.html, marked with `PLACEHOLDER` comments:
1. Calendly inline embed (booking section) — mailto fallback is live until then.
2. Hungarian Experiment YouTube link (measurement section) — currently `href="#"`.
