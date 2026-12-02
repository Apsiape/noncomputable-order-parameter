A noncomputable order parameter at a fixed temperature
One lattice model whose spontaneous magnetization is exactly a computable
constant times a sum over the programs that never halt
Seth Douglas and Nidhal Mghirbi
Version 1.0.0, December 2026

Build from this directory using an existing pdfLaTeX installation, three times:
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
MiKTeX users may add -disable-installer.
No bibliography processor, shell escape, or package installation is required.

Run the exact finite check with Python 3.8 or later, from programs/:
python check_thresholds.py
The program uses only the standard library and exact rational arithmetic and
finishes in a few seconds. Expected final line:
PASS: all checks (15228 comparisons)
programs/README.txt says what the program checks and what it does not;
programs/check_thresholds.output.txt is the output of one run.

main.pdf is the built paper; main.tex and its included sources form the complete
source. abstract-text.tex is the LaTeX abstract and abstract.txt its plain-text
form.
