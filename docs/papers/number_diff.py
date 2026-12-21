#!/usr/bin/env python3
"""List the numbers that an edit of the manuscripts removes or adds, and where each removed number still stands (issue #318).

Rule 7 of issue #318: an edit may remove a repeated statement, but it may not change a number or drop the only statement of a
claim.  This script reads the diff of the .tex files of both papers against a base revision (comment lines ignored), collects
the numbers on the removed and the added lines, and, for every number that leaves the text, prints where the same number still
appears in the edited paper (article and supplement), or NOWHERE.  The reader then confirms, claim by claim, that the
remaining place states the same claim.  Dates, decimals, percentages and counts with thousands separators are numbers;
single digits are left out (they are section numbers, list labels and small counts of words).

    ~/miniconda3/envs/AutoGex/bin/python docs/papers/number_diff.py origin/main
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
NUMBER = re.compile(r"\d{4}-\d{2}-\d{2}|\d+(?:\{,\}\d{3})+(?:\.\d+)?|\d+(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d{2,}")


def norm(tok: str) -> str:
    return tok.replace("{,}", ",")


def numbers(line: str) -> list[str]:
    line = re.sub(r"\\(?:ref|label|cite[pt]?|eqref|input|includegraphics)\{[^}]*\}", " ", line)
    return [norm(t) for t in NUMBER.findall(line)]


def diff_lines(base: str):
    out = subprocess.run(["git", "diff", "--unified=0", base, "--", "docs/papers/electronics/latex/*.tex",
                          "docs/papers/openweights/latex/*.tex"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    paper, removed, added = None, {}, {}
    for line in out.split("\n"):
        if line.startswith("+++ b/"):
            paper = line[6:].split("/")[2]
        elif line.startswith("-") and not line.startswith("---") and not line[1:].lstrip().startswith("%"):
            removed.setdefault(paper, Counter()).update(numbers(line[1:]))
        elif line.startswith("+") and not line.startswith("+++") and not line[1:].lstrip().startswith("%"):
            added.setdefault(paper, Counter()).update(numbers(line[1:]))
    return removed, added


def where(paper: str, tok: str) -> list[str]:
    hits = []
    for f in sorted((ROOT / "docs/papers" / paper / "latex").glob("*.tex")):
        for no, line in enumerate(f.read_text().split("\n"), 1):
            if not line.lstrip().startswith("%") and tok in numbers(line):
                hits.append(f"{f.stem}:{no}")
    return hits


def main(base: str) -> int:
    removed, added = diff_lines(base)
    for paper in sorted(set(removed) | set(added)):
        r, a = removed.get(paper, Counter()), added.get(paper, Counter())
        print(f"===== {paper}: numbers on removed lines {sum(r.values())}, on added lines {sum(a.values())}")
        left = sorted(set(r) - set(a), key=lambda t: (len(t), t))
        print(f"-- numbers that leave the edited lines ({len(left)}), with where they still stand:")
        for tok in left:
            hits = where(paper, tok)
            print(f"   {tok:>12}  {'NOWHERE' if not hits else ', '.join(hits[:8]) + (' ...' if len(hits) > 8 else '')}")
        new = sorted(set(a) - set(r), key=lambda t: (len(t), t))
        print(f"-- numbers that enter the text ({len(new)}): {', '.join(new) if new else 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "origin/main"))
