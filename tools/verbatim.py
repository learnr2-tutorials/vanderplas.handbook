#!/usr/bin/env python3
"""Check a tutorial .qmd against its source .ipynb under CC BY-NC-ND 3.0 US.

Lists each prose sentence in the tutorial as:
- BOOK: exact verbatim substring of the notebook's Markdown cells
- NEAR: not verbatim, but shares an 8+ word run with the notebook (likely an
  accidental adaptation that violates CC BY-NC-ND -- fix to exact verbatim or
  rewrite completely in our own words!)
- OURS: original prose

Usage: python3 tools/verbatim.py <tutorial.qmd> <chapter.ipynb>
"""
import json
import re
import sys

qmd_path, ipynb_path = sys.argv[1], sys.argv[2]
qmd = open(qmd_path, encoding="utf-8").read()
nb = json.load(open(ipynb_path, encoding="utf-8"))

norm = lambda s: re.sub(r"\s+", " ", s).strip()
md_text = "\n\n".join(
    "".join(c["source"]) for c in nb["cells"] if c.get("cell_type") == "markdown"
)
book = norm(md_text)

# Build 8-gram set of normalized words from the book (excluding standard license/title words)
words_of = lambda s: re.findall(r"[a-z0-9]+", s.lower())
book_words = words_of(book)
book_ngrams = {
    tuple(book_words[i : i + 8]) for i in range(max(0, len(book_words) - 7))
}

# Strip YAML and fenced blocks from tutorial
body = re.sub(r"^---.*?^---", "", qmd, count=1, flags=re.S | re.M)
body = re.sub(r"^(`{3,}).*?^\1\s*$", "", body, flags=re.S | re.M)

n_book = 0
n_near = 0
for para in re.split(r"\n\s*\n", body):
    para = norm(para)
    if not para or para.startswith("#") or para.startswith("{{"):
        continue
    for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z`*\[])", para):
        if sent in book:
            n_book += 1
            print("BOOK  " + sent[:140])
            continue
        # Ignore the standard Introduction/Summary link & license sentences
        if "jakevdp.github.io/PythonDataScienceHandbook" in sent or "CC BY-NC-ND 3.0 US license" in sent:
            print("OURS  " + sent[:140])
            continue
        sw = words_of(sent)
        near = any(
            tuple(sw[i : i + 8]) in book_ngrams for i in range(max(0, len(sw) - 7))
        )
        if near:
            n_near += 1
            print("NEAR! " + sent[:140])
        else:
            print("OURS  " + sent[:140])

print(f"\n{n_book} verbatim BOOK sentence(s); {n_near} NEAR-MISS adapted sentence(s)")
if n_near > 0:
    sys.exit(1)
