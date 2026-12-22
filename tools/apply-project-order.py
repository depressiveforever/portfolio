#!/usr/bin/env python3
"""Apply the portfolio's single source of truth for project order and numbering.

Usage (from any directory):
    python tools/apply-project-order.py          # rewrite the four listing pages
    python tools/apply-project-order.py --check  # verify pages match without writing

tools/project-order.json maps each page to its ordered card groups. Every project
card carries data-order-group and data-order-key attributes. The script only
reorders complete <article> blocks inside their groups and rewrites the leading
NN / number; all markup, captions, links, attributes and line endings are kept.
No third-party modules and no build step are required.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tools" / "project-order.json"
ARTICLE = re.compile(r'<article\b[^>]*\bdata-order-group="([^"]+)"[^>]*>.*?</article>', re.DOTALL)
OPENING = re.compile(r"<article\b[^>]*>")
GROUP = re.compile(r'\bdata-order-group="([^"]+)"')
KEY = re.compile(r'\bdata-order-key="([^"]+)"')
NUMBER = re.compile(r'(<div class="number">)(\d{2})( / )')


def fail(message: str) -> None:
    raise SystemExit(f"project-order: {message}")


def load_manifest() -> dict:
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        fail(f"cannot read {MANIFEST.relative_to(ROOT)}: {exc}")
    pages, groups = data.get("pages"), data.get("groups")
    if not isinstance(pages, dict) or not isinstance(groups, dict) or not pages or not groups:
        fail("manifest needs non-empty 'pages' and 'groups' objects")
    for group, keys in groups.items():
        if not isinstance(keys, list) or not keys or any(not isinstance(k, str) or not k for k in keys):
            fail(f"group {group!r} must be a non-empty list of keys")
        if len(set(keys)) != len(keys):
            fail(f"group {group!r} contains duplicate keys")
    for page, sequence in pages.items():
        if not isinstance(sequence, list) or not sequence or len(set(sequence)) != len(sequence):
            fail(f"page {page!r} must list each group once")
        unknown = [g for g in sequence if g not in groups]
        if unknown:
            fail(f"page {page!r} references unknown groups: {unknown}")
        if not isinstance(page, str) or Path(page).name != page or not page.endswith(".html"):
            fail(f"invalid page path {page!r}")
    return data


def number(block: str, value: int, key: str) -> str:
    found = NUMBER.findall(block)
    if len(found) != 1:
        fail(f"card {key!r} must contain exactly one leading NN / number, found {len(found)}")
    return NUMBER.sub(lambda m: f"{m.group(1)}{value:02d}{m.group(3)}", block, count=1)


def process(page: str, sequence: list, groups: dict) -> tuple[str, list[str], str]:
    path = ROOT / page
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        fail(f"cannot read {page}: {exc}")

    # Every project card must be opted in; skill cards have no project class.
    all_articles = list(OPENING.finditer(text))
    labelled = list(ARTICLE.finditer(text))
    for match in all_articles:
        opening = match.group(0)
        is_project = re.search(r'class="[^"]*\bcard project\b', opening)
        if is_project and not GROUP.search(opening):
            fail(f"{page}: a project card is missing data-order-group near offset {match.start()}")

    expected_keys = {group: groups[group] for group in sequence}
    per_group: dict[str, list[re.Match]] = {group: [] for group in sequence}
    for match in labelled:
        opening = match.group(0)[: match.group(0).index(">") + 1]
        group, key = GROUP.search(opening), KEY.search(opening)
        if not group or not key:
            fail(f"{page}: a project card needs both data-order-group and data-order-key")
        group, key = group.group(1), key.group(1)
        if group not in per_group:
            fail(f"{page}: card {key!r} belongs to group {group!r}, which is not listed for this page")
        per_group[group].append((match, key))

    index = 0
    for group in sequence:
        wanted = expected_keys[group]
        for match, _ in per_group[group]:
            if index >= len(labelled) or labelled[index] is not match:
                fail(f"{page}: group {group!r} cards must be contiguous and groups must follow manifest page order {sequence}")
            index += 1
        actual = [key for _, key in per_group[group]]
        if sorted(actual) != sorted(wanted):
            missing = sorted(set(wanted) - set(actual))
            extra = sorted(set(actual) - set(wanted))
            fail(f"{page}: group {group!r} differs from manifest (missing={missing}, extra={extra})")
        for _, key in per_group[group]:
            if actual.count(key) != 1:
                fail(f"{page}: duplicate data-order-key {key!r} in group {group!r}")

    parts, cursor, results = [], 0, []
    counter = 0
    for group in sequence:
        owned = per_group[group]
        first, last = owned[0][0], owned[-1][0]
        gaps = [text[earlier[0].end():later[0].start()] for earlier, later in zip(owned, owned[1:])]
        if any(gap.strip() for gap in gaps):
            fail(f"{page}: cards in group {group!r} must be separated only by whitespace")
        # Keep the group's dominant indentation; legacy pages may mix two and three spaces.
        separator = max(gaps, key=lambda gap: (gaps.count(gap), -gaps.index(gap))) if gaps else "\r\n"
        by_key = {key: match.group(0) for match, key in owned}
        rendered = []
        for key in groups[group]:
            counter += 1
            if counter > 99:
                fail(f"{page}: two-digit numbering exhausted")
            rendered.append(number(by_key[key], counter, key))
        parts.extend([text[cursor:first.start()], separator.join(rendered)])
        cursor = last.end()
        results.append(f"{group}: " + ", ".join(f"{i:02d} {key}" for i, key in enumerate(groups[group], start=counter - len(groups[group]) + 1)))
    parts.append(text[cursor:])
    return "".join(parts), results, text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="verify without writing; exit 1 if pages are out of date")
    args = parser.parse_args()
    data = load_manifest()
    planned = []
    for page, sequence in data["pages"].items():
        updated, results, original = process(page, sequence, data["groups"])
        planned.append((page, updated, original, results))
    stale = False
    for page, updated, original, results in planned:
        if updated == original:
            state = "up to date"
        elif args.check:
            state, stale = "OUT OF DATE", True
        else:
            (ROOT / page).write_bytes(updated.encode("utf-8"))
            state = "updated"
        print(f"{page}: {state}")
        for line in results:
            print(f"  {line}")
    if stale:
        fail("pages do not match tools/project-order.json; run python tools/apply-project-order.py")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
