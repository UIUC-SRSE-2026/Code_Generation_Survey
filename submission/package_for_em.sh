#!/bin/sh
# Build a flat submission directory. Editorial Manager cannot process
# subfolders, so figures are copied alongside the source. \graphicspath
# already includes ./ so no \includegraphics path needs changing.
set -e
SRC="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$SRC/submission/em_package}"
mkdir -p "$OUT"
cd "$SRC/Code_Generation_Survey"
cp main.tex main.bib macros.tex math_commands.tex "$OUT/"
cp elsarticle.cls elsarticle-num.bst elsarticle-harv.bst elsarticle-num-names.bst "$OUT/"
cp fancyhdr.sty "$OUT/" 2>/dev/null || true
for f in *.png *.pdf; do
  case "$f" in main.pdf|main-accepted.pdf) continue ;; esac
  [ -f "$f" ] && cp "$f" "$OUT/"
done
for f in figures/*; do [ -f "$f" ] && cp "$f" "$OUT/"; done
cp "$SRC/submission/highlights.txt" "$OUT/" 2>/dev/null || true
echo "Flat package written to $OUT"
echo "Before submitting: set \\showassignmentsfalse and resolve the red markers."
echo "Then build there:  cd $OUT && pdflatex main && bibtex main && pdflatex main && pdflatex main"
