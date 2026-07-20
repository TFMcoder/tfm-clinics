#!/usr/bin/env python3
"""Deterministic checks for tfm-clinics (DEV_TEMPLATE P1: truth comes from outside the model).

Usage:
  python checks.py            # baseline checks, must always pass
  python checks.py --launch   # baseline + launch gate (no unresolved placeholders)
"""
import sys
import re
from pathlib import Path

ROOT = Path(__file__).parent
failures = []


def check(name, cond, detail=""):
    if cond:
        print(f"  PASS  {name}")
    else:
        print(f"  FAIL  {name}  {detail}")
        failures.append(name)


def main():
    launch = "--launch" in sys.argv

    # --- files exist ---
    index = ROOT / "index.html"
    cname = ROOT / "CNAME"
    check("index.html exists", index.exists())
    check("CNAME exists", cname.exists())
    if failures:
        return finish()

    html = index.read_text(encoding="utf-8")
    cname_val = cname.read_text(encoding="utf-8").strip()

    # --- deploy config ---
    check("CNAME is clinics.truefocusmind.ca", cname_val == "clinics.truefocusmind.ca",
          f"got: {cname_val!r}")

    # --- stream separation (hard boundary) ---
    check("no reference to coach subdomain", "coach.truefocusmind.ca" not in html)
    lowered = html.lower()

    # --- locked copy: economics ---
    for token in ["$249", "$99", "30%", "$597", "$1,992"]:
        check(f"economics figure present: {token}", token in html)

    # --- locked copy: conservative evidence wording ---
    check("evidence: 'small reduction in pain' present", "small reduction in pain" in html)
    check("evidence: low-quality grading disclosed", "low-quality" in html)
    check("no inflated pain-cure claims", "pain cure" not in lowered.replace("not as a pain cure", "")
          and "cures pain" not in lowered and "eliminate pain" not in lowered)

    # --- contact + compliance ---
    check("contact is ben@truefocusmind.ca", "ben@truefocusmind.ca" in html)
    check("scope disclaimer present", "not a regulated health service" in html)
    check("no forms collecting PII", "<form" not in lowered)

    # --- launch gate ---
    if launch:
        check("no PLACEHOLDER comments remain", "PLACEHOLDER" not in html)
        check("no dead '#' hrefs", 'href="#"' not in html)
        check("Calendly embed present", "calendly" in lowered)

    return finish()


def finish():
    print()
    if failures:
        print(f"RED — {len(failures)} failing: {', '.join(failures)}")
        sys.exit(1)
    print("GREEN — all checks passed")
    sys.exit(0)


if __name__ == "__main__":
    main()
