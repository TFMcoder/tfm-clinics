# DECISIONS.md — tfm-clinics

Append-only log. New decisions get the next number. Reversals are new entries, not edits.

- **D1 (2026-07-20) — Separate repo per stream.** The clinics funnel lives in its own repo (`tfm-clinics`), fully separated from the performance-coaching repo/subdomain. Rationale: the two audiences (clinic owners vs. performance clients) must never see each other's funnel; GitHub Pages also allows one custom domain per repo. Mission Control may reference this repo as a stream item, but content lives here only.
- **D2 (2026-07-20) — Static single-file site, no framework, no build step.** Rationale: one-page B2B funnel; anything more adds maintenance without conversion value.
- **D3 (2026-07-20) — Evidence copy locked conservative.** Page states: small reduction in pain (low-quality evidence); high-quality evidence for reduced depressive symptoms; moderate-quality for quality of life (Hilton et al. 2017; RAND RR-1317). Claims may be softened, never strengthened. Rationale: clinically trained audience; candor is the differentiator.
- **D4 (2026-07-20) — Published economics.** $249 program fee, +$99 optional Creyos add-on, 30% clinic share ($597 per cohort of 8). Any change is a human gate because prospects anchor on the public page.
- **D5 (2026-07-20) — Contact address.** Public contact is ben@truefocusmind.ca (no hello@ mailbox exists). Cold outreach sends from a separate Workspace address on a subdomain; ben@ is reply-to/public contact only.
- **D6 (2026-07-20) — Launch gate.** The page may not be referenced in any outreach email until `python checks.py --launch` is green (Calendly embed + case-study link resolved, HTTPS enforced).
