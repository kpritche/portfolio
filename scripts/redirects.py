"""Write redirect pages for addresses the site used before December 2026.

Run after the build: python scripts/redirects.py portfolio/_build/html /portfolio
"""

import sys
from pathlib import Path

REDIRECTS = {
    "overview": "",
    "fye-materials": "engr-131",
    "overview-1": "church-technology",
    "python-tools": "church-technology",
    "church-automation": "church-technology",
    "self-hosting": "home-infrastructure",
    "overview-2": "live-production",
    "live-audio-systems": "live-production",
    "network-infrastructure": "live-production",
    "automation-control": "live-production",
}


def main(root: str, base: str) -> None:
    site = Path(root)
    for old, new in REDIRECTS.items():
        target = site / new / "index.html"
        page = site / old / "index.html"
        if not target.is_file():
            sys.exit(f"redirect target is missing: {target}")
        if page.exists():
            sys.exit(f"a real page already lives at {page}")
        url = f"{base.rstrip('/')}/{new}"
        page.parent.mkdir(parents=True)
        page.write_text(
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<title>Kory Pritchett</title><link rel="canonical" href="{url}">'
            f'<meta http-equiv="refresh" content="0; url={url}"></head>'
            f'<body><a href="{url}">{url}</a></body></html>\n'
        )
    print(f"wrote {len(REDIRECTS)} redirects")


if __name__ == "__main__":
    main(*sys.argv[1:3])
