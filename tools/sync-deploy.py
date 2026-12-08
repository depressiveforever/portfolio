#!/usr/bin/env python3
"""Sync the publishable static site into deploy/ for manual Cloudflare upload.

Only files that belong on the public site are copied. Internal notes, git data,
review screenshots and tooling are skipped.

Usage:
    python tools/sync-deploy.py           # copy
    python tools/sync-deploy.py --dry-run # list only
"""

from __future__ import annotations

import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "deploy"

PAGES = [
    "index.html",
    "en.html",
    "ru.html",
    "portfolio.html",
    "portfolio-ru.html",
    "donate.html",
    "donate-ru.html",
    "404.html",
]
ROOT_FILES = ["robots.txt", "sitemap.xml"]
ASSET_DIRS = ["assets"]

SKIP_DIRS = {"__pycache__", "node_modules", "review-screenshots", "docs", "github", "deploy"}
# og:image lives in assets/preview.png and is published
SKIP_FILES: set[str] = set()


def wanted() -> list[Path]:
    out: list[Path] = []
    for name in PAGES + ROOT_FILES:
        p = ROOT / name
        if p.is_file():
            out.append(p)
    for d in ASSET_DIRS:
        base = ROOT / d
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            rel = p.relative_to(ROOT).as_posix()
            if not p.is_file() or rel in SKIP_FILES:
                continue
            if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
                out.append(p)
    return out


def prune(files: list[Path], dry: bool) -> int:
    """Remove files in deploy/ that are no longer part of the site."""
    keep = {p.relative_to(ROOT).as_posix() for p in files}
    removed = 0
    for p in sorted(DEST.rglob("*"), reverse=True):
        rel = p.relative_to(DEST).as_posix()
        if rel in keep:
            continue
        if dry:
            print(f"remove {rel}")
            removed += 1
        elif p.is_dir():
            if not any(p.iterdir()):
                p.rmdir()
        else:
            p.unlink()
            removed += 1
    return removed


def main() -> int:
    dry = "--dry-run" in sys.argv
    files = wanted()
    copied = changed = same = 0
    DEST.mkdir(parents=True, exist_ok=True)
    for src in files:
        rel = src.relative_to(ROOT)
        dst = DEST / rel
        if dst.is_file() and filecmp.cmp(src, dst, shallow=False):
            same += 1
            continue
        changed += 1
        if dry:
            print(f"update {rel}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied += 1
    print(f"{'would update' if dry else 'updated'}: {changed}  unchanged: {same}  total: {len(files)}")
    removed = prune(files, dry)
    if removed:
        print(f"{'would remove' if dry else 'removed'}: {removed} stale file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

