#!/usr/bin/env python3
"""Measure Paper A and Paper B against the writing rules of issue #318 (read only).

For each paper: pages of the article and the supplement and the page on which each section starts (from the built PDFs),
words of the abstract, cited works with the number older than 2015, works cited in more than one part, and per part the
counts of code identifiers (\\ident, \\texttt), paths and URLs (\\path, \\url), issue numbers and words that talk about the
software (script, pipeline, repository, parquet, commit, code, fix, earlier draft).  Comment lines are not counted.

    ~/miniconda3/envs/AutoGex/bin/python docs/papers/measure_papers.py            # both papers
    ~/miniconda3/envs/AutoGex/bin/python docs/papers/measure_papers.py electronics
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPERS = {"electronics": "Regan_Xie_Electronics", "openweights": "Regan_Xie_OpenWeights"}
SOFTWARE = re.compile(r"(?i)\bearlier draft|\bscript\b|\bpipeline\b|\brepository\b|\bparquet\b|\bcommit\b|\bfix(ed)?\b|\bcode\b")
ISSUE = re.compile(r"(?<![\w{])#\d{2,4}\b|(?i:issue)~?\s*\d{2,3}\b")


def text(path: Path) -> str:
    return "\n".join(l for l in path.read_text().split("\n") if not l.lstrip().startswith("%"))


def braced(s: str, start: int) -> str:
    depth, j = 1, start
    while depth:
        depth += (s[j] == "{") - (s[j] == "}")
        j += 1
    return s[start:j - 1]


def years(bib: Path, keys) -> dict:
    out = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", bib.read_text(), re.S):
        k = m.group(1).strip()
        if k in keys:
            y = re.search(r"year\s*=\s*[{\"]?(\d{4})", m.group(2))
            out[k] = int(y.group(1)) if y else None
    return out


def measure(paper: str) -> None:
    main = PAPERS[paper]
    d = HERE / paper / "latex"
    mainf = (d / f"{main}.tex").read_text()
    parts = re.findall(r"^\\input\{\./([^}]+)\}", mainf, re.M)
    sup = sorted(p.stem for p in d.glob("S*.tex"))
    main_text = text(d / f"{main}.tex")
    abstract = braced(mainf, mainf.index("\\abstract{") + len("\\abstract{"))
    words = len(re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", abstract).split())
    print(f"===== {paper}")
    print(f"abstract: {words} words")
    cites: dict[str, list[str]] = {}
    for name, body in [(main, main_text)] + [(p, text(d / f"{p}.tex")) for p in parts + sup]:
        for m in re.finditer(r"\\cite[pt]?\{([^}]*)\}", body):
            for k in m.group(1).split(","):
                cites.setdefault(k.strip(), []).append(name)
    yrs = years(d / "references.bib", cites)
    old = sorted(k for k, y in yrs.items() if y and y < 2015)
    print(f"cited works: {len(cites)}; older than 2015: {len(old)} ({', '.join(old)})")
    multi = {k: sorted(set(v)) for k, v in cites.items() if len(v) > 1}
    print(f"works cited more than once: {len(multi)}")
    for k, v in sorted(multi.items()):
        print(f"    {k}: {len(cites[k])} times in {', '.join(v)}")
    tot = dict(ident=0, path=0, issue=0, software=0)
    print("per part (words, \\ident+\\texttt, \\path+\\url, issue numbers, software words):")
    for p in parts + sup:
        t = text(d / f"{p}.tex")
        c = dict(ident=len(re.findall(r"\\(?:ident|texttt)\{", t)), path=len(re.findall(r"\\(?:path|url)\{", t)),
                 issue=len(ISSUE.findall(t)), software=len(SOFTWARE.findall(t)))
        for k in tot:
            tot[k] += c[k]
        print(f"    {p:24s} {len(t.split()):6d}  " + "  ".join(f"{k}={v}" for k, v in c.items()))
    print(f"    total: {tot}")
    try:
        import fitz
        for pdf in (d / f"{main}.pdf", d / f"{main}_Supplement.pdf"):
            doc = fitz.open(pdf)
            heads = []
            for no, page in enumerate(doc, 1):
                for line in page.get_text().split("\n"):
                    if re.match(r"^\d\. [A-Z][a-z]", line) or line.strip() in ("References",):
                        heads.append(f"p{no} {line.strip()[:32]}")
            print(f"{pdf.name}: {len(doc)} pages" + (f"; sections: {'; '.join(heads)}" if heads else ""))
    except ImportError:
        print("(PyMuPDF not available: no page counts)")


if __name__ == "__main__":
    for paper in sys.argv[1:] or list(PAPERS):
        measure(paper)
