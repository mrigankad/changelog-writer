#!/usr/bin/env python3
"""Lint a CHANGELOG.md in Keep a Changelog form, restricted to four groups.

Usage:
    python -I lint_changelog.py CHANGELOG.md

Checks:
    - "# Changelog" title
    - version headers "## [X.Y.Z] - YYYY-MM-DD" or "## [Unreleased]"
    - real ISO dates, no duplicate versions, newest first, Unreleased on top
    - group names limited to Added, Changed, Fixed, Removed; no empty groups
    - breaking entries ("Breaking:" prefix) have a "**Breaking changes**" block
      with numbered migration steps, placed before the first group
    - no commit-hash-only lines; no entry that starts with a commit hash
    - no internal jargon (word list and conventional-commit prefixes)
    - entries link to a pull request; vague one-liners are flagged

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import datetime
import re

VERSION_RE = re.compile(r"^##\s+\[([^\]]+)\](?:\s+-\s+(.+?))?\s*$")
GROUP_RE = re.compile(r"^###\s+(.+?)\s*$")
BULLET_RE = re.compile(r"^\s*[-*]\s+(.*\S)\s*$")
HASH_ONLY_RE = re.compile(r"^\s*[-*]\s*\[?[0-9a-f]{7,40}\]?(\s*\([^)]*\))?\s*$", re.IGNORECASE)
HASH_START_RE = re.compile(r"^\s*[-*]\s*[0-9a-f]{7,40}\s+\S", re.IGNORECASE)
PR_RE = re.compile(r"#\d+\b|\]\(https?://")
BLOCK_RE = re.compile(r"^\*\*Breaking changes\*\*\s*$", re.IGNORECASE)
NUMBERED_RE = re.compile(r"^\s*\d+\.\s+\S")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z.-]+)?$")
ALLOWED_GROUPS = ["Added", "Changed", "Fixed", "Removed"]
BREAKING_PREFIX = re.compile(r"^Breaking:", re.IGNORECASE)

JARGON_WORDS = [
    "WIP", "hotfix", "fixup", "squash", "rebase", "cherry-pick", "eslint",
    "tsconfig", "linter", "codemod", "monorepo", "mock", "stub", "TODO", "sha",
]
JARGON_PREFIX = re.compile(
    r"^\s*(feat|fix|chore|refactor|ci|perf|docs|build|test)(\([^)]*\))?!?:\s", re.IGNORECASE)
VAGUE_ENTRIES = ["various fixes", "misc", "minor fixes", "some fixes", "bug fixes",
                 "improvements", "updates", "small changes"]


def parse(text):
    """Return (has_title, versions). Each version is a dict with its lines."""
    lines = text.splitlines()
    has_title = False
    for raw in lines:
        if raw.strip():
            has_title = raw.strip().lower().startswith("# changelog")
            break
    versions = []
    cur = None
    group = None
    in_block = False
    for raw in lines:
        line = raw.rstrip()
        vm = VERSION_RE.match(line)
        if vm:
            cur = {"label": vm.group(1).strip(), "date": vm.group(2), "line": line,
                   "groups": [], "entries": [], "outside": [], "block": False,
                   "block_pos_ok": True, "block_numbered": False, "in_block": False,
                   "breaking_entries": 0}
            versions.append(cur)
            group = None
            in_block = False
            continue
        if cur is None:
            continue
        if line.startswith("## "):
            cur = None
            group = None
            continue
        if BLOCK_RE.match(line.strip()):
            cur["block"] = True
            cur["block_pos_ok"] = not cur["groups"]
            in_block = True
            group = None
            continue
        gm = GROUP_RE.match(line)
        if gm:
            cur["groups"].append(gm.group(1).strip())
            group = gm.group(1).strip()
            in_block = False
            continue
        if in_block and NUMBERED_RE.match(line):
            cur["block_numbered"] = True
            continue
        bm = BULLET_RE.match(line)
        if bm and group is not None:
            text_entry = bm.group(1)
            cur["entries"].append({"group": group, "raw": line.strip(), "text": text_entry})
            if BREAKING_PREFIX.match(text_entry):
                cur["breaking_entries"] += 1
        elif bm and group is None and line.strip():
            cur["outside"].append(line.strip())
    return has_title, versions


def semver_key(label):
    m = SEMVER_RE.match(label)
    if not m:
        return None
    return tuple(int(x) for x in m.groups()[:3])


def run(text):
    res = []

    def add(status, msg):
        res.append((status, msg))

    has_title, versions = parse(text)
    add("OK" if has_title else "WARN", "file starts with '# Changelog' title"
        if has_title else "no '# Changelog' title on the first line")
    if not versions:
        add("FAIL", "no version sections found (expected '## [X.Y.Z] - YYYY-MM-DD')")
        return res

    labels = [v["label"] for v in versions]
    dup = sorted({x for x in labels if labels.count(x) > 1})
    if dup:
        add("FAIL", f"duplicate version(s): {', '.join(dup)}")
    else:
        add("OK", "no duplicate versions")

    if "Unreleased" in labels and labels.index("Unreleased") != 0:
        add("FAIL", "[Unreleased] must be the first version section")

    hash_only, hash_start, jargon, vague, no_pr = [], [], [], [], []
    for v in versions:
        label = v["label"]
        if label == "Unreleased":
            add("OK", "[Unreleased] section present")
        elif semver_key(label) is None:
            add("FAIL", f"version '{label}' is not semantic (X.Y.Z)")
        if label != "Unreleased":
            if not v["date"] or not v["date"].strip():
                add("FAIL", f"[{label}] has no date; use '- YYYY-MM-DD'")
            elif not DATE_RE.match(v["date"]):
                add("FAIL", f"[{label}] date '{v['date']}' is not YYYY-MM-DD")
            else:
                try:
                    datetime.date.fromisoformat(v["date"])
                    add("OK", f"[{label}] dated {v['date']}")
                except ValueError:
                    add("FAIL", f"[{label}] date '{v['date']}' is not a real calendar date")

        seen = set()
        for g in v["groups"]:
            if g not in ALLOWED_GROUPS:
                add("FAIL", f"[{label}] group '{g}' is not allowed; use Added, Changed, Fixed or Removed")
            if g in seen:
                add("FAIL", f"[{label}] group '{g}' appears more than once")
            seen.add(g)
        for g in ALLOWED_GROUPS:
            if g in v["groups"] and not any(e["group"] == g for e in v["entries"]):
                add("FAIL", f"[{label}] group '{g}' is empty; delete the heading")
        if not v["groups"] and not v["block"]:
            add("WARN", f"[{label}] has no groups or entries")

        if v["breaking_entries"] and not v["block"]:
            add("FAIL", f"[{label}] has Breaking: entries but no '**Breaking changes**' block")
        if v["block"]:
            if not v["block_pos_ok"]:
                add("FAIL", f"[{label}] the breaking changes block must come before the first group")
            if not v["block_numbered"]:
                add("FAIL", f"[{label}] breaking changes block has no numbered migration steps")
            else:
                add("OK", f"[{label}] breaking changes block with migration steps")
        if v["outside"]:
            add("WARN", f"[{label}] {len(v['outside'])} bullet(s) outside any group")

        for e in v["entries"]:
            raw, txt = e["raw"], e["text"]
            if HASH_ONLY_RE.match(raw):
                hash_only.append(raw)
                continue
            if HASH_START_RE.match(raw):
                hash_start.append(raw)
            if JARGON_PREFIX.match(txt):
                jargon.append(raw)
            else:
                for w in JARGON_WORDS:
                    if re.search(r"\b" + re.escape(w) + r"\b", txt, re.IGNORECASE):
                        jargon.append(raw)
                        break
            low = re.sub(r"\(.*?\)|\[.*?\]", "", txt).strip().lower().rstrip(".")
            if low in VAGUE_ENTRIES:
                vague.append(raw)
            if not PR_RE.search(txt):
                no_pr.append(raw)

    # Ordering: released versions newest first
    keys = [semver_key(x) for x in labels if x != "Unreleased"]
    if all(k is not None for k in keys) and len(keys) > 1:
        if keys == sorted(keys, reverse=True):
            add("OK", "released versions are newest first")
        else:
            add("WARN", "released versions are not in newest-first order")

    for title, items, bad_ok in (
        ("commit-hash-only lines", hash_only, "no commit-hash-only lines"),
        ("entries that start with a commit hash", hash_start, "no entries start with a commit hash"),
        ("internal jargon", jargon, "no internal jargon"),
        ("vague one-line entries", vague, "no vague one-line entries"),
    ):
        if items:
            status = "FAIL" if title in ("commit-hash-only lines", "internal jargon") else "WARN"
            for raw in items[:5]:
                add(status, f"{title}: {raw[:70]}")
            if len(items) > 5:
                add(status, f"{title}: {len(items) - 5} more not shown")
        else:
            add("OK", bad_ok)

    if no_pr:
        for raw in no_pr[:5]:
            add("WARN", f"entry has no pull request link: {raw[:70]}")
        if len(no_pr) > 5:
            add("WARN", f"{len(no_pr) - 5} more entries have no pull request link")
    else:
        add("OK", "every entry links to a pull request")
    return res


def score(res):
    total = len(res)
    if not total:
        return 0
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    return round(100 * (ok + 0.5 * warn) / total)


def main():
    ap = argparse.ArgumentParser(description="Lint a CHANGELOG.md in Keep a Changelog form.")
    ap.add_argument("changelog", help="path to CHANGELOG.md")
    args = ap.parse_args()
    try:
        with open(args.changelog, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        print(f"Could not read {args.changelog}: {exc}")
        print("Score: 0/100")
        return 0

    res = run(text)
    print(f"Changelog check: {args.changelog}")
    print()
    for status, msg in res:
        print(f"[{status:<4}] {msg}")
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    fail = sum(1 for s, _ in res if s == "FAIL")
    print()
    print(f"OK {ok}  WARN {warn}  FAIL {fail}  of {len(res)} checks")
    print(f"Score: {score(res)}/100")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
