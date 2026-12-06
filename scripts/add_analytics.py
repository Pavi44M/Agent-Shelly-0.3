"""Add Cloudflare Web Analytics (privacy-first visit counts) to every page in docs/.

Runs at the end of scripts/build_site.py, so regenerated pages keep it. Safe to run
again: pages that already have the beacon are left alone.

What it changes on each page:
- adds the Cloudflare beacon script just before </body>;
- lets that one script load in the page's Content-Security-Policy
  (script-src gains https://static.cloudflareinsights.com, connect-src gains
  https://cloudflareinsights.com). Nothing else in the policy changes.

The beacon sets no cookies and does not track visitors across sites. Set the
environment variable SHELLY_CF_BEACON_TOKEN to "" to switch it off.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CF_BEACON_TOKEN = os.environ.get("SHELLY_CF_BEACON_TOKEN", "9e5765fd04064d20a55060bb5b387f2c")
SCRIPT_HOST = "https://static.cloudflareinsights.com"
REPORT_HOST = "https://cloudflareinsights.com"
MARK = "<!-- Cloudflare Web Analytics -->"

CSP_RE = re.compile(r'(<meta[^>]+http-equiv="Content-Security-Policy"[^>]+content=")([^"]*)(")', re.I)


def _patch_csp(policy: str) -> str:
    parts = [p.strip() for p in policy.split(";") if p.strip()]
    names = [p.split()[0].lower() for p in parts]
    out = []
    for p in parts:
        name, *vals = p.split()
        low = name.lower()
        if low == "script-src" and SCRIPT_HOST not in vals:
            vals = [v for v in vals if v != "'none'"] + [SCRIPT_HOST]
        if low == "connect-src" and REPORT_HOST not in vals:
            vals = [v for v in vals if v != "'none'"] + [REPORT_HOST]
        out.append(" ".join([name] + vals))
    default = next((p.split()[1:] for p in parts if p.split()[0].lower() == "default-src"), ["'self'"])
    base = [v for v in default if v != "'none'"]
    if "script-src" not in names:
        out.append(" ".join(["script-src"] + base + [SCRIPT_HOST]))
    if "connect-src" not in names:
        out.append(" ".join(["connect-src"] + base + [REPORT_HOST]))
    return "; ".join(out)


def patch(html: str, token: str) -> str:
    if MARK in html or "</body>" not in html:
        return html
    html = CSP_RE.sub(lambda m: m.group(1) + _patch_csp(m.group(2)) + m.group(3), html, count=1)
    beacon = (f"{MARK}<script defer src=\"{SCRIPT_HOST}/beacon.min.js\" "
              f"data-cf-beacon='{{\"token\": \"{token}\"}}'></script><!-- End Cloudflare Web Analytics -->")
    i = html.rfind("</body>")
    return html[:i] + beacon + html[i:]


def main() -> int:
    token = CF_BEACON_TOKEN.strip()
    if not re.fullmatch(r"[0-9a-f]{32}", token or "0"*32) and token:
        print("add_analytics: token is not a 32-character hex string, skipped")
        return 0
    if not token or token == "__TOKEN__":
        print("add_analytics: no token set, skipped")
        return 0
    changed = 0
    for page in sorted(DOCS.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        new = patch(text, token)
        if new != text:
            page.write_text(new, encoding="utf-8")
            changed += 1
    print(f"add_analytics: beacon added to {changed} page(s)")
    return 0


if __name__ == "__main__":
    main()
