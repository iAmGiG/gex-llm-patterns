#!/usr/bin/env python3
r"""Build the arXiv source package of Paper A and Paper B from their Overleaf packages (decision D-39, issue #316).

arXiv publishes the LaTeX source of every submission, so the package keeps no comment: the ``% src:`` notes, the TODO
markers and the guidance comments of the sources stay in the repository.  The script

  1. unpacks ``docs/papers/<paper>/overleaf/<Main>_overleaf.zip`` (written and test-compiled by ``build.sh --overleaf``;
     it is refused when a source file of the paper is newer than the zip) into a reference folder and compiles it there
     (pdflatex, bibtex, pdflatex, pdflatex for the article; pdflatex twice for the supplement);
  2. copies the folder, strips every comment from the paper's own ``.tex`` files (lstlisting bodies are kept as they are;
     a comment that ends a line of text keeps its ``%`` so that no space appears; a line that is only a comment is
     dropped), keeps only the preprint branch of every ``\ifpreprint ... \else ... \fi`` (the journal wording stays in the
     repository), replaces ``references.bib`` with the ``.bbl`` of step 1, and drops the Overleaf note;
  3. compiles the stripped folder in the same way without bibtex and checks that both PDFs have the same pages and the
     same text, page by page, as the PDFs of step 1, that no ``.tex`` file of the package holds a ``%`` comment, a local
     path or a TODO marker, and that the article is in preprint mode (no "submitted to", no MDPI logo);
  4. writes ``docs/papers/<paper>/arxiv/<Main>_arxiv.zip`` (git-ignored).

The article and the supplement are two top-level files.  On upload, mark both as top-level; arXiv joins their PDFs, and
both its ordering rules (the order of 00README and the alphanumeric order) put the article first, because
``<Main>.tex`` sorts before ``<Main>_Supplement.tex``.

Usage (repository root; run ``docs/papers/build_all.sh --overleaf`` first)::

    python docs/papers/arxiv_package.py                  # both papers
    python docs/papers/arxiv_package.py electronics      # one paper
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXLIVE = os.environ.get("TEXLIVE_BIN", "/mnt/bst/a100/yxie2/cregan1/texlive/2026/bin/x86_64-linux")
PAPERS = {"electronics": "Regan_Xie_Electronics", "openweights": "Regan_Xie_OpenWeights"}
VERBATIM = ("lstlisting", "verbatim", "Verbatim")
LOCAL_PATH = re.compile(r"/(?:mnt|home|tmp|Users)/")
PREPRINT_BRANCH = re.compile(r"(?<!\\newif)\\ifpreprint(?![A-Za-z])(.*?)(?:\\else(?![A-Za-z])(.*?))?\\fi(?![A-Za-z])", re.S)


def resolve_preprint(text: str) -> str:
    """Keep the preprint branch of each \\ifpreprint ... [\\else ...] \\fi (not nested; run after strip_comments)."""
    return PREPRINT_BRANCH.sub(lambda m: m.group(1), text)


def first_comment(line: str) -> int:
    """Index of the first % that starts a comment (not escaped by an odd number of backslashes), or -1."""
    for m in re.finditer("%", line):
        k, slashes = m.start() - 1, 0
        while k >= 0 and line[k] == "\\":
            slashes, k = slashes + 1, k - 1
        if slashes % 2 == 0:
            return m.start()
    return -1


def verbatim_lines(text: str) -> set:
    """Line numbers (from 1) inside a verbatim body, the \\begin and \\end lines included."""
    lines, inside, opened = set(), None, None
    for n, line in enumerate(text.split("\n"), 1):
        if inside:
            lines.add(n)
            if f"\\end{{{inside}}}" in line:
                inside = None
            continue
        opened = next((env for env in VERBATIM if f"\\begin{{{env}}}" in line), None)
        if opened:
            lines.add(n)
            if f"\\end{{{opened}}}" not in line:
                inside = opened
    return lines


def strip_comments(text: str) -> str:
    out, inside = [], None
    for line in text.split("\n"):
        if inside:
            out.append(line)
            if f"\\end{{{inside}}}" in line:
                inside = None
            continue
        start = next((env for env in VERBATIM if f"\\begin{{{env}}}" in line), None)
        p = first_comment(line)
        if start and (p < 0 or line.index(f"\\begin{{{start}}}") < p):
            out.append(line)  # the rest of the line opens a verbatim body; keep it whole
            if f"\\end{{{start}}}" not in line:
                inside = start
            continue
        if p < 0:
            out.append(line.rstrip())
        elif line[:p].strip():
            out.append(line[:p] + "%")  # keep the % so that the line ending adds no space
        # else: a line that is only a comment is dropped
    return "\n".join(out)


def run(cmd, cwd: Path) -> None:
    env = {**os.environ, "PATH": f"{TEXLIVE}:{os.environ['PATH']}"}
    env.pop("TEXINPUTS", None)
    env.pop("BSTINPUTS", None)
    done = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    if done.returncode != 0 and cmd[0] != "bibtex":
        raise SystemExit(f"{' '.join(cmd)} failed in {cwd}:\n{done.stdout[-3000:]}")


def compile_folder(folder: Path, main: str, bibtex: bool) -> None:
    run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{main}.tex"], folder)
    if bibtex:
        run(["bibtex", main], folder)
    for _ in range(2):
        run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{main}.tex"], folder)
    for _ in range(2):
        run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{main}_Supplement.tex"], folder)


def page_texts(pdf: Path):
    import fitz
    return [page.get_text() for page in fitz.open(pdf)]


def package(paper: str) -> Path:
    main = PAPERS[paper]
    folder = HERE / paper
    overleaf = folder / "overleaf" / f"{main}_overleaf.zip"
    if not overleaf.exists():
        raise SystemExit(f"{overleaf} not found: run docs/papers/build_all.sh --overleaf first")
    sources = list((folder / "latex").glob("*.tex")) + list((folder / "latex").glob("*.bib"))
    newest = max(sources, key=lambda p: p.stat().st_mtime)
    if newest.stat().st_mtime > overleaf.stat().st_mtime:
        raise SystemExit(f"{newest.name} is newer than {overleaf.name}: run docs/papers/build_all.sh --overleaf first")
    with tempfile.TemporaryDirectory() as tmp:
        ref, out = Path(tmp) / "reference", Path(tmp) / "arxiv"
        with zipfile.ZipFile(overleaf) as z:
            z.extractall(ref)
        compile_folder(ref, main, bibtex=True)
        build_outputs = shutil.ignore_patterns("*.aux", "*.log", "*.out", "*.blg", "*.pdf", "*.toc", "*.fls", "*.bbl", "*.bib",
                                               "README_overleaf.md")
        # only the top folder holds build outputs; Definitions/ keeps its logo PDFs
        shutil.copytree(ref, out, ignore=lambda folder, names: build_outputs(folder, names) if Path(folder) == ref else set())
        shutil.copy2(ref / f"{main}.bbl", out / f"{main}.bbl")
        for tex in out.glob("*.tex"):
            tex.write_text(resolve_preprint(strip_comments(tex.read_text())))
        bad = []
        for tex in out.glob("*.tex"):
            body = tex.read_text()
            verbatim = verbatim_lines(body)
            for n, line in enumerate(body.split("\n"), 1):
                p = first_comment(line)
                if p >= 0 and line[p + 1:].strip() and n not in verbatim:
                    bad.append(f"{tex.name}:{n}: comment left")
                if LOCAL_PATH.search(line) or "TODO(" in line or re.search(r"\\ifpreprint(?![A-Za-z])", line) and "\\newif" not in line:
                    bad.append(f"{tex.name}:{n}: local path or TODO marker")
        main_text = (out / f"{main}.tex").read_text()
        if "\\preprinttrue" not in main_text:
            bad.append(f"{main}.tex is not in preprint mode (\\preprinttrue)")
        compile_folder(out, main, bibtex=False)
        for name in (main, f"{main}_Supplement"):
            a, b = page_texts(ref / f"{name}.pdf"), page_texts(out / f"{name}.pdf")
            if len(a) != len(b):
                bad.append(f"{name}.pdf: {len(a)} pages before stripping, {len(b)} after")
            else:
                bad.extend(f"{name}.pdf page {k}: text differs after stripping" for k, (x, y) in enumerate(zip(a, b), 1) if x != y)
        article = "".join(page_texts(out / f"{main}.pdf"))
        for phrase in ("submitted to", "Submitted to", "possible open access publication", "www.mdpi.com"):
            if phrase in article:
                bad.append(f"{main}.pdf still says '{phrase}'")
        if bad:
            raise SystemExit(f"{paper}: package refused:\n  " + "\n  ".join(bad[:40]))
        for junk in out.glob("*"):  # top folder only: the build outputs of step 3
            if junk.suffix in (".aux", ".log", ".out", ".blg", ".pdf", ".toc", ".fls"):
                junk.unlink()
        target = folder / "arxiv" / f"{main}_arxiv.zip"
        target.parent.mkdir(exist_ok=True)
        target.unlink(missing_ok=True)
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(out.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(out).as_posix())
        pages = (len(page_texts(ref / f"{main}.pdf")), len(page_texts(ref / f"{main}_Supplement.pdf")))
        print(f"{paper}: {target.relative_to(HERE.parent.parent)} ({target.stat().st_size / 1e6:.1f} MB, "
              f"{sum(1 for _ in zipfile.ZipFile(target).namelist())} files); article {pages[0]} pages, supplement {pages[1]} pages; "
              "text identical to the unstripped build; top-level files: "
              f"{main}.tex, {main}_Supplement.tex")
        return target


def main(argv) -> int:
    wanted = argv or list(PAPERS)
    unknown = [p for p in wanted if p not in PAPERS]
    if unknown:
        raise SystemExit(f"unknown paper(s) {unknown}; choose from {list(PAPERS)}")
    for paper in wanted:
        package(paper)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
