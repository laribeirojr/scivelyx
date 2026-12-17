#!/usr/bin/env python3
"""Check that the routes of the SciVelyx website answer HTTP 200.

    python scripts/check_routes.py                 # serve _site/ on a free local port and check it
    python scripts/check_routes.py --base URL      # check a published site, e.g. https://laribeirojr.github.io/scivelyx/

The routes are every page of _site/ (``…/index.html`` asked as ``…/``), every PDF manual of ``downloads/`` and the
routes the applications open from their Help menus (``ROUTES_APPS``), in English and Portuguese. Run
``python scripts/build_site.py`` first. Exit status 0 only when every route answers 200.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
APPS = ("graphs", "md", "dft", "math", "notebook")
#: routes opened by the applications themselves (Help ▸ User manual, Video tutorials, Report a problem …)
ROUTES_APPS = [f"{lang}{app}/{part}" for lang in ("", "pt-br/") for app in APPS for part in ("", "docs/")]


def routes() -> list[str]:
    out = set(ROUTES_APPS) | {"", "pt-br/"}
    for f in SITE.rglob("*"):
        rel = f.relative_to(SITE).as_posix()
        if rel.endswith("index.html"):
            out.add(rel[: -len("index.html")])
        elif rel.endswith(".pdf"):
            out.add(rel)
    return sorted(out)


def status(url: str) -> int:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "scivelyx-check-routes"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except OSError:
        return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="", help="a published site's address (default: serve _site/ locally)")
    a = ap.parse_args()
    if not SITE.is_dir():
        print("no _site/: run python scripts/build_site.py first")
        return 2
    srv = None
    base = a.base
    if not base:
        class Quiet(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *args):
                pass
        handler = functools.partial(Quiet, directory=str(SITE))
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}/"
    base = base.rstrip("/") + "/"
    bad = []
    rs = routes()
    for r in rs:
        code = status(base + r)
        if code != 200:
            bad.append((code, r))
    if srv:
        srv.shutdown()
    for code, r in bad:
        print(f"  FAIL  {code}  /{r}")
    print(f"{len(rs) - len(bad)} of {len(rs)} routes answered 200 at {base}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
