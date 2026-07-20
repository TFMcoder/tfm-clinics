# SECURITY.md — tfm-clinics

Scaled to a static public site. Every rule below is enforced by `checks.py` or a hook, not by memory (DEV_TEMPLATE P2).

1. **No secrets in the repo — ever.** This site needs zero credentials. The Calendly embed uses a public URL only. If any task appears to need an API key committed here, it belongs in a different repo; stop and ask.
2. **No PII collection on this site.** No `<form>` elements (enforced by checks.py). All conversion goes through Calendly or mailto. Adding any data-collection form is a human gate and would trigger privacy-policy obligations — do not add one casually.
3. **CASL alignment.** The site footer must always identify the business (TrueFocus Mind, London, Ontario) and a working contact address. Enforced by checks.py (`ben@truefocusmind.ca` present).
4. **Scope claims.** The disclaimer "not a regulated health service" must remain on the page (enforced by checks.py). Removing or weakening it exposes Ben to regulatory risk with a clinical audience.
5. **Stream separation as a security property.** No links or assets from/to the performance stream (enforced by checks.py: no `coach.truefocusmind.ca` reference). Treat cross-stream leakage like a data leak: revert first, discuss after.
6. **Destructive git ops** (force-push, hard reset) require explicit human confirmation, per DEV_TEMPLATE PreToolUse policy.
