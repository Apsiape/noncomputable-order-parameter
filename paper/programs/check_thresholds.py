"""Exact-arithmetic check of the noise bounds of Proposition 3.5 and Table 3,
and of the finite arithmetic used in Sections 2, 4, 5, 6 and 14.

Standard library only; every comparison is between exact rationals
(fractions.Fraction).  Decimal figures are printed for orientation only.

Setting.  The space-time graph has vertex set Z^l x Z^4 x Z, with l the
logical dimension (l = 2, 3 or 4).  One edge changes the time by one, every
logical coordinate by at most one, and the transverse l^1 norm by at most 11.
Hence the ball of radius r has at most

    (2r+1)^(l+1) (22r+1)^4  <=  C (r+1)^n,   C = 2^(l+1) 22^4,  n = l+5,

vertices, and for 0 < y < 1 the generating function of distances satisfies

    Z_G(y) = (1-y) sum_r |Ball(r)| y^r  <=  Z := C n! / (1-y)^n,

because (r+1)^n <= (r+1)(r+2)...(r+n) = n! binom(r+n, n).

Quantities checked, at the replacement rate eps = 10^-30:

    lambda  = eps Z y^-100                  (must be < 1)
    kappa   = eps Z y^-150                  (must be <= 1/100)
    p_bound = eps + eps Z lambda/(1-lambda) (must be <= 10^-9)

All three are increasing in eps, so the bounds hold for every 0 < eps <= 10^-30.

Run:  python check_thresholds.py
Exit status 0 and a final line "PASS: all checks" on success.
"""
import sys
from fractions import Fraction as F
from math import comb, factorial

EPS = F(1, 10**30)
checks = 0


def require(condition, text):
    global checks
    if not condition:
        print("FAIL:", text)
        sys.exit(1)
    checks += 1


def bounds(l, y, eps=EPS):
    n = l + 5
    C = 2 ** (l + 1) * 22 ** 4
    Z = C * factorial(n) / (1 - y) ** n
    lam = eps * Z / y ** 100
    kap = eps * Z / y ** 150
    return Z, lam, kap


# 1. The elementary inequalities behind the volume bound.
for r in range(0, 400):
    for l in (2, 3, 4):
        n = l + 5
        require((2 * r + 1) ** (l + 1) * (22 * r + 1) ** 4
                <= 2 ** (l + 1) * 22 ** 4 * (r + 1) ** n,
                "ball bound, l=%d r=%d" % (l, r))
        require((r + 1) ** n <= factorial(n) * comb(r + n, n),
                "(r+1)^n <= n! binom(r+n,n), n=%d r=%d" % (n, r))
print("PASS: ball and binomial inequalities for r < 400, l = 2, 3, 4")

# 2. The series identity sum_r binom(r+n,n) y^r = (1-y)^-(n+1), tested through
#    its defining recurrence on coefficients (finite difference of order n+1).
for n in (7, 8, 9):
    for r in range(0, 60):
        s = sum((-1) ** i * comb(n + 1, i) * comb(r - i + n, n)
                for i in range(0, min(r, n + 1) + 1))
        require(s == (1 if r == 0 else 0), "series identity n=%d r=%d" % (n, r))
print("PASS: generating-function identity, n = 7, 8, 9")

# 3. The three noise bounds.
print()
print(" l    y     lambda        kappa         p_bound")
table = {}
for l in (2, 3, 4):
    for y in (F(93, 100), F(94, 100), F(95, 100)):
        Z, lam, kap = bounds(l, y)
        require(lam < 1, "lambda < 1, l=%d y=%s" % (l, y))
        p = EPS + EPS * Z * lam / (1 - lam)
        require(kap <= F(1, 100), "kappa <= 1/100, l=%d y=%s" % (l, y))
        require(p <= F(1, 10**9), "p_bound <= 10^-9, l=%d y=%s" % (l, y))
        table[(l, y)] = (lam, kap, p)
        print(" %d  %.2f  %.7e  %.7e  %.7e" % (l, float(y), float(lam), float(kap), float(p)))
print("PASS: lambda < 1, kappa <= 1/100, p_bound <= 10^-9 in all nine cases")

# 4. The specific rational upper bounds quoted in Table 3 (y = 93/100).
quoted = {
    2: (F(17, 10**10), F(62, 10**9), F(19, 10**22)),
    3: (F(38, 10**8), F(15, 10**6), F(98, 10**18)),
    4: (F(96, 10**6), F(36, 10**4), F(65, 10**13)),
}
for l, (qlam, qkap, qp) in quoted.items():
    lam, kap, p = table[(l, F(93, 100))]
    require(lam <= qlam, "quoted lambda, l=%d" % l)
    require(kap <= qkap, "quoted kappa, l=%d" % l)
    require(p <= qp, "quoted p_bound, l=%d" % l)
print("PASS: the quoted bounds of Table 3")

# 5. Monotonicity in eps, sampled: smaller positive rates give smaller values.
for l in (2, 3, 4):
    y = F(93, 100)
    prev = None
    for e in (F(1, 10**30), F(1, 10**31), F(1, 10**40), F(1, 10**100)):
        Z, lam, kap = bounds(l, y, e)
        p = e + e * Z * lam / (1 - lam)
        if prev is not None:
            require(lam < prev[0] and kap < prev[1] and p < prev[2],
                    "monotone in eps, l=%d" % l)
        prev = (lam, kap, p)
print("PASS: sampled monotonicity in eps")

# 6. The vote (Section 4): flag rate, debit and the constants c_* and C.
GAMMA = F(1, 10**33)
eps_gamma = 1 - (1 - 2 * GAMMA) ** 65
require(eps_gamma <= 130 * GAMMA, "flag rate <= 130 gamma")
require(eps_gamma <= EPS, "flag rate <= 10^-30")
B0 = F(1, 64)
P_MARK = F(1, 10**9)
require(table[(2, F(93, 100))][2] <= P_MARK, "mark probability <= 10^-9 for l=2")
require(P_MARK < B0 < F(1, 2), "p < b_0 < 1/2")
c_low = 1 - P_MARK - B0
c_high = 1 - B0
require(c_low >= F(62, 64) and c_high == F(63, 64), "62/64 <= c_* <= 63/64")
require(c_low * F(1, 4) >= B0, "c_* theta >= b_0 when theta >= 1/4")
# report probabilities (1 +- g (A - b_0))/2 lie strictly between 0 and 1
for g in (0, 1):
    for a in (0, 1):
        q = (1 + g * (a - B0)) / 2
        require(0 < q < 1, "report probability in (0,1)")
print("PASS: flag rate, debit and bounds on c_*")

# 7. Ising sheets at inverse temperature log 2 (Sections 5 and 6).
prev = None
for J in range(1, 8):
    sinh2K = (F(4) ** J - F(1, 4) ** J) / 2          # sinh(2 J log 2)
    require(sinh2K > 1, "coupling above critical, J=%d" % J)
    m8 = 1 - sinh2K ** -4                             # Yang: m^8
    require(m8 == 1 - (F(2) / (F(4) ** J - F(1, 4) ** J)) ** 4, "formula for m^8")
    require(0 < m8 < 1, "0 < m^8 < 1, J=%d" % J)
    if prev is not None:
        require(m8 > prev, "m^8 increases with J")
    prev = m8
m8_plane = 1 - F(8, 15) ** 4
require(m8_plane == F(46529, 50625), "m_*^8 = 46529/50625")
# C = m_* c_* lies in (15/16, 1): compare eighth powers
require(m8_plane * c_low ** 8 > F(15, 16) ** 8, "C > 15/16")
require(m8_plane * c_high ** 8 < 1, "C < 1")
# the reading channel of one bit and its inverse
for J in range(1, 6):
    a = 1 - (F(2) / (F(4) ** J - F(1, 4) ** J)) ** 4
    M = [[(1 + a) / 2, (1 - a) / 2], [(1 - a) / 2, (1 + a) / 2]]
    Minv = [[(a + 1) / (2 * a), (a - 1) / (2 * a)], [(a - 1) / (2 * a), (a + 1) / (2 * a)]]
    for i in range(2):
        for k in range(2):
            s = sum(M[i][j] * Minv[j][k] for j in range(2))
            require(s == (1 if i == k else 0), "inverse of the reading channel")
        require(sum(Minv[i]) == 1, "inverse channel preserves constants")
print("PASS: Ising sheets, the constant C and the reading channel")

# 8. Colour energies at log 2, equations (2.1)-(2.2).
for L in range(1, 6):
    for nmax in range(1, 12):
        for n in range(1, nmax + 1):
            if 2 ** L * n < nmax:
                continue
            zero = 2 ** L * n - nmax
            total = (2 ** L - 1) * nmax
            require(0 <= zero <= total, "number of zero-energy colours in range")
            weight = zero + (total - zero) * F(1, 2 ** L)
            require(weight == (2 ** L - 1) * n, "colour sum")
print("PASS: colour energies")

# 9. Thermal decoration at z = 1/2 (Lemma 6.10), and the signed levels
#    (Proposition 6.9): pay = 1 - b_0/2, pay u > b_0, b_0 <= c_*/4, 0 < q < 1.
#    K_MINUS below is the payment "pay" of the minus mode.
K_MINUS = 1 - B0 / 2
for u_bar in (1 - P_MARK, F(1)):
    c_star = u_bar - B0
    require(K_MINUS * P_MARK < B0 < K_MINUS * u_bar, "k p < b_0 < k u")
    require(K_MINUS * u_bar - c_star == B0 * (1 - u_bar / 2) > 0, "k u - c_* = b_0 (1 - u/2)")
    require(0 < c_star / (K_MINUS * u_bar) < 1, "0 < q < 1")
    require(B0 <= c_star / 4, "b_0 <= c_*/4")
    require(0 < (1 - K_MINUS) / 2 and (1 + K_MINUS) / 2 < 1, "minus-mode report probability")
z = F(1, 2)
P0, P1 = 44 * z, 6 + 6 * z + 32 * z ** 4
require(6 + 6 + 32 == 44, "44 colours")
require(P0 == 22 and P1 == 11 and P1 / P0 == z, "P_1/P_0 = 1/2")
require((6 * z + 4 * 32 * z ** 4) / P1 == 1 and (44 * z) / P0 == 1, "equal logarithmic derivatives")
Qp, Qm = 1 + 2 * z ** 2, 3 * z
require(Qp == Qm == F(3, 2), "Q_+ = Q_- = 3/2")
dQp, dQm = (4 * z ** 2) / Qp, (3 * z) / Qm
require(dQp == F(2, 3) and dQm == 1, "logarithmic derivatives of Q")
require(-F(1, 2) * (dQp - dQm) == F(1, 6), "h'(log 2) = 1/6")
require(-F(1, 2) * (dQp + dQm) == -F(5, 6), "a = -B - 5/6")
print("PASS: thermal decoration")

# 10. Addresses (Lemma 6.5): levels and the 16-site test.
def level(d):
    """Level of an integer d != 0: m+1 if the leading base-4 digit is 1, else 0."""
    m = 0
    while d % 4 == 0:
        d //= 4
        m += 1
    return m + 1 if d % 4 == 1 else 0

for n in (1, 2, 3):
    for alpha in range(0, 70, 7):
        for start in range(-70, 70, 3):
            window = [i for i in range(start, start + 4 ** n) if i != alpha]
            count = sum(1 for i in window if level(i - alpha) == n)
            # the residue class of level n has exactly one point in 4^n consecutive integers
            require(count == 1, "one site of level n in 4^n consecutive sites")
for alpha in range(0, 64):
    for start in range(alpha - 40, alpha + 40):
        for exceptional in (0, 1):
            s = {}
            for i in range(start, start + 16):
                s[i] = exceptional if i == alpha else (1 if level(i - alpha) >= 1 else 0)
            full = [c for c in range(4)
                    if all(s[i] == 1 for i in range(start, start + 16) if i % 4 == c)]
            require(full == [(alpha + 1) % 4], "16 sites determine the address modulo 4")
third = sum(F(1, 4 ** n) for n in range(1, 40))
require(F(1, 3) - third == F(1, 3 * 4 ** 39), "levels have total density 1/3")
for n in range(1, 12):
    require(sum(F(1, 4 ** m) for m in range(n + 1, 60)) < F(1, 3) * F(1, 4 ** n),
            "tail below 4^-n / 3")
print("PASS: addresses")

# 11. Routing (Proposition 14.1): one copy step and its inverse.
for m in range(2, 7):
    for J in range(1, 7):
        w = F(1, 2 ** J)
        row = 1 + (m - 1) * w
        lam = (1 - w) / (1 + (m - 1) * w)
        require(0 < lam < 1, "0 < lambda < 1")
        require(1 / row == F(1, m) + lam * (1 - F(1, m)), "diagonal of the copy channel")
        require(w / row == (1 - lam) / m, "off-diagonal of the copy channel")
        for r in (1, 2, 3):
            # K_r = Pi + lam^r (1 - Pi), inverse Pi + lam^-r (1 - Pi): entries
            kd, ko = F(1, m) + lam ** r * (1 - F(1, m)), F(1, m) - lam ** r / m
            id_, io = F(1, m) + lam ** -r * (1 - F(1, m)), F(1, m) - lam ** -r / m
            require(kd * id_ + (m - 1) * ko * io == 1, "K K^-1 diagonal")
            require(kd * io + ko * id_ + (m - 2) * ko * io == 0, "K K^-1 off-diagonal")
print("PASS: routing")

print()
print("PASS: all checks (%d comparisons)" % checks)
