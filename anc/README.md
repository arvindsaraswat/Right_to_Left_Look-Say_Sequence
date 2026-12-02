# Right-to-left look-and-say: finite growth certificate

Primary rule: start with "1"; scan maximal equal-digit runs from right to left;
append each count followed by its digit. Equivalently U(s)=LS(reverse(s)).
Terms: 1, 11, 21, 1112, 1231, 11131211, 2112111331, ... (OEIS A006711).

The previous convention T(s)=reverse(LS(s)) is A022481. It is related by
U=R T R. Corresponding seed-1 terms are reversals, with identical lengths.
All block strings, replacement lists, and the initial list have been reversed
to make this certificate directly describe U. Block-count matrices are unchanged.

Run `python3 verify.py` (standard library only). Where included, also run
`python3 audit.py` for the second implementation. Do not use Python -O for
verify.py because that script uses assertions.

Exact checks establish the initial decomposition at term 26, all 158 block
identities, and closure of 306 boundary pairs with distinct touching digits.
The count matrix has a primitive 132-block component present in the seed
population; other components have spectral radius at most 1. Exact integer
Collatz bounds give 1.3 < lambda < 1.4. Perron-Frobenius theory then gives
L_n ~ C lambda^n, C>0, and L_(n+1)/L_n -> lambda.

Since lambda is an eigenvalue of an integer matrix, it is an algebraic integer.
A rational algebraic integer would be an integer; the strict bounds exclude
that possibility. Hence lambda is irrational.

The verified characteristic polynomial is x^65 (x-1)(x+1)^2 Q(x), with Q monic
of degree 64. Thus degree(lambda) <=64; exact minimal degree and irreducibility
remain unresolved. Decimal approximation (not interval-certified digits):
1.3269488766970358241432356386875176961778649496287790495186933214.

verify.py computes the characteristic polynomial by exact Newton identities.
audit.py checks the supplied polynomial by exact matrix substitution instead;
it does not independently establish that this is the characteristic polynomial.
It also proves B^64 positive and checks complete ordered strings at terms 26-34.

This is an AI-assisted working draft with two implementations from the same
workflow, not independent human review. Prior publication of the growth result
is unresolved. The published 1993 Lakhtakia-Pickover article (25(3), 189-192) has now been examined. It does not define this right-to-left iteration or establish its growth theorem; its closing reverse-sequence question concerns recovering predecessors. This comparison does not establish priority across other literature. The seed-1
result does not assert universality, minimal blocks, or a new sequence.
