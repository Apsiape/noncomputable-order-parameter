Programs for "A noncomputable order parameter at a fixed temperature"
Version 1.0.0, December 2026

check_thresholds.py
    Exact-arithmetic check of the noise bounds of Proposition 3.5 and
    Table 3 of the paper, and of the finite arithmetic of Sections 2, 4, 5,
    6 and 14. Python 3, standard library only. All comparisons are between
    exact rationals (fractions.Fraction); decimal figures are printed for
    orientation only.

Run, from this directory:

    python check_thresholds.py

(use python3 where that is the name of the Python 3 interpreter). The run
takes a few seconds, prints one PASS line per block and ends with

    PASS: all checks (15228 comparisons)

A failed comparison prints FAIL with its description and exits with status 1.

What is checked, for the logical dimensions l = 2, 3, 4:
  - (2r+1)^(l+1) (22r+1)^4 <= 2^(l+1) 22^4 (r+1)^(l+5) and
    (r+1)^n <= n! binom(r+n, n) for r < 400 (both are proved for all r in
    the paper; the finite check guards against misprints), and the
    coefficient form of sum_r binom(r+n,n) y^r = (1-y)^-(n+1);
  - at eps = 10^-30 and y = 93/100, 94/100, 95/100:
        lambda = eps Z y^-100 < 1,
        kappa  = eps Z y^-150 <= 1/100,
        eps + eps Z lambda/(1-lambda) <= 10^-9,
    with Z = 2^(l+1) 22^4 (l+5)! / (1-y)^(l+5);
  - the nine rational upper bounds printed in Table 3 (y = 93/100);
  - on sample values, that the three quantities decrease with eps.

Also checked:
  - the vote of Section 4: flag rate 1 - (1 - 2 gamma)^65 <= 10^-30 at
    gamma = 10^-33; p < b_0 = 1/64; 62/64 <= c_* <= 63/64; c_*/4 >= b_0;
    report probabilities strictly between 0 and 1;
  - Ising sheets at inverse temperature log 2: sinh(2 J log 2) > 1 and the
    value of m_J^8 for J <= 7; m_*^8 = 46529/50625; 15/16 < C < 1; the
    inverse of the reading channel of one bit;
  - the colour sum of equations (2.1)-(2.2), on a range of numerators;
  - the inequalities on pay and q in Proposition 6.9;
  - the values and logarithmic derivatives at z = 1/2 in Lemma 6.10;
  - Lemma 6.5: one site of level n in 4^n consecutive sites (n <= 3), and
    the 16-site test for the address modulo 4, on a range of integer
    addresses and windows;
  - the copy channel of Proposition 14.1 and its inverse, for 2 to 6 letters.

What is not checked: the contour construction, the probability estimates,
the debit bound, the entropy argument, the comparison argument, the
simulation theorems and every statement about Gibbs states. These rest on
the proofs in the paper and on the cited results. No tile set is computed
and no energy table is generated.
