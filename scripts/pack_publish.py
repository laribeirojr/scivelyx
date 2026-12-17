#!/usr/bin/env python3
"""Write ``_publish/``: the tree that may be public, and check it.

Mirrors ``scripts/pack_publish.py`` of the Evidentia site's source. SciVelyx's site has no private source repository,
so ``_publish/`` is the files git tracks in this repository minus what must never be public (``PRIVATE``); the
script fails when a tracked file is private, when a file is too large for GitHub, or when a line of the
confidentiality list (``scripts/banned.txt``, outside git) appears in any text file. Use it before pushing a large
change, and to make the copy kept in the Drive mirror (``CLAUDE-APPLICATIONS/scivelyx-suite/03-site/``).

    python scripts/pack_publish.py            # writes and checks _publish/
    python scripts/pack_publish.py --zip OUT  # ... and a deterministic zip of it (for the Drive mirror)
"""
from __future__ import annotations

import argparse
import fnmatch
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_publish"
#: never public, even if someone adds them to git by mistake
PRIVATE = ["scripts/banned.txt", "*.env", ".env*", "*secret*", "*token*", "NUPITEC*", "*INPI*", "*-source.zip",
           "*.bundle", "input/*"]
TEXT = {".html", ".md", ".css", ".js", ".json", ".toml", ".txt", ".py", ".yml", ".yaml", ".svg", ".xml"}
MAX_FILE = 50 * 1024 * 1024


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return sorted(p for p in out.decode().split("\0") if p)


def banned() -> list[re.Pattern]:
    f = ROOT / "scripts" / "banned.txt"
    if not f.is_file():
        return []
    return [re.compile(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", default="")
    a = ap.parse_args()
    files = tracked()
    problems = [f"private file tracked: {p}" for p in files
                if any(fnmatch.fnmatch(p, pat) or fnmatch.fnmatch(Path(p).name, pat) for pat in PRIVATE)]
    pats = banned()
    if OUT.exists():
        shutil.rmtree(OUT)
    for p in files:
        src = ROOT / p
        if not src.is_file():
            continue
        if src.stat().st_size > MAX_FILE:
            problems.append(f"file above 50 MB: {p}")
        if pats and src.suffix.lower() in TEXT and p != "scripts/pack_publish.py":  # its own PRIVATE list
            text = src.read_text(encoding="utf-8", errors="replace")
            for pat in pats:
                if pat.search(text):
                    problems.append(f"confidential pattern {pat.pattern!r} in {p}")
        dst = OUT / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    for msg in problems:
        print("  FAIL ", msg)
    note = "" if pats else " (scripts/banned.txt absent: confidentiality list SKIPPED)"
    print(f"{len(files)} tracked files in _publish/{note}")
    if a.zip and not problems:
        with zipfile.ZipFile(a.zip, "w", zipfile.ZIP_DEFLATED) as z:
            for p in files:
                if (OUT / p).is_file():
                    info = zipfile.ZipInfo(p, date_time=(2026, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, (OUT / p).read_bytes())
        print("zip:", a.zip)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
