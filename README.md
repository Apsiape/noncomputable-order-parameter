# A noncomputable order parameter at a fixed temperature

## One lattice model whose spontaneous magnetization is exactly a computable constant times a sum over the programs that never halt

Seth Douglas and Nidhal Mghirbi. Preprint, version 1.0.0, December 2026. [Archive DOI](https://doi.org/10.5281/zenodo.24757891) (all versions); version 1.0.0: [10.5281/zenodo.24757892](https://doi.org/10.5281/zenodo.24757892).

## Abstract

Can an order parameter of one lattice model at one temperature fail to be computable? We prove that there is a translation-invariant finite-range model on Z^9, with a finite alphabet and nonnegative integer energies, and a one-site sign, reversed by an exact symmetry of the model, whose largest mean over translation-invariant Gibbs states at inverse temperature log 2 is exactly C times the sum of 4^(-n) over the programs n that never halt, with C computable. So this spontaneous magnetization is Turing equivalent to the halting problem. The same model has a latent heat at log 2 equal to one third of that number; it comes from a second sign, through a decoration that works for any model with integer energies. For a computable family of models on Z^7 it is Pi^0_2-complete to decide whether an odd one-site sign has zero mean in all translation-invariant Gibbs states. The algorithm computing the family is not exhibited: it hard-codes a tile set given by a simulation theorem. The proof uses a comparison theorem for the noisy automata built here, with five shifted copies of each local check and rational noise rate at most 10^(-30): every translation-invariant stationary state is stochastically dominated by the state of the same noisy automaton run from the noise-free field that the state displays. For one model with energies 0 and 1 this makes the largest invariant Gibbs density of a set of letters Turing equivalent to the halting problem; no symmetry reverses that observable, and the temperature depends on an unknown alphabet size. The limits: tile sets are not exhibited; the main model is the space-time model of a noisy computation with unknown couplings, so log 2 only fixes the energy unit; the order is built in and only its value is noncomputable; the oddness comes from a decoupled Ising model; only translation-invariant Gibbs states are controlled.

## Archive contents

- `paper/` contains the manuscript PDF, the LaTeX sources, the plain-text abstract and build instructions.
- `paper/programs/` holds the exact finite check (Python standard library only), a README that says what the program checks, and the output of one run.
- The root contains citation metadata, licensing information and `SHA256SUMS`, the SHA-256 digest of every distributed file except the checksum list itself. Verify it from the archive root with `sha256sum -c SHA256SUMS`.

## Build the paper

From `paper/`, run three pdfLaTeX passes:

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

MiKTeX users may add `-disable-installer`. No bibliography program, external images or shell escape is required. [Build instructions](paper/README.txt)

## Run the program

From `paper/programs/`, with Python 3.8 or later and the standard library only:

```sh
python3 check_thresholds.py
```

The expected final line is `PASS: all checks (15228 comparisons)` (exit status 0); the run takes a few seconds. The program checks, in exact rational arithmetic, the noise bounds of Proposition 3.5 and Table 3 and the finite arithmetic used in Sections 2, 4, 5, 6 and 14. It does not verify any statement about Gibbs states, and no tile set is computed. [What the program checks](paper/programs/README.txt)

## Note on AI assistance

The language models Claude Opus 5.5, Claude Fable 5.2, GPT-6.2 Sol and GPT-6.2 Astra assisted with this work; the authors take responsibility for every claim (see "How this work was done" in the paper).

## Citation and license

Douglas, Seth, and Nidhal Mghirbi (2026). *A noncomputable order parameter at a fixed temperature: one lattice model whose spontaneous magnetization is exactly a computable constant times a sum over the programs that never halt*. Version 1.0.0. Zenodo. https://doi.org/10.5281/zenodo.24757892. [Citation metadata](CITATION.cff)

Paper and documentation are licensed under CC BY 4.0; the program under MIT or Apache-2.0, at your option. [Licensing details](RIGHTS.md)
