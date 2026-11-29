# Exact basis gate

Run `python3 basis_gate.py`. It uses only the Python standard library, constructs its own Taylor-jet matrices and checks both primes. No saved certificate or reference answer is read. `--output path.json` optionally saves a reproducible witness.

The phase is

$$
Q(z;U,V,W)=(z^2+W)^4/8-U(z^2+W)^2/2-V(z^2+W).
$$

The raw moments are

$$
I_{j,d}=\frac{1}{2\pi i}\int_{\Gamma_j}z^d e^{Q(z)}\,dz,
$$

with successive rays at $\pi/8+j\pi/4$. Extend the seven reported cycles by $\Gamma_7=-\sum_{j=0}^6\Gamma_j$.

Evenness gives $I_{j+4,d}=(-1)^{d+1}I_{j,d}$. For odd $d$, it also gives $\sum_{j=0}^3I_{j,d}=0$. Keep cycles 0 through 3 for even moments 0,2,4,6, and cycles 0 through 2 for odd moments 1,3,5. These are the twenty-five normal generators.

The insertion operator is

$$
D_z+Q_z=D_z+z^7+3Wz^5+(3W^2-2U)z^3+(W^3-2UW-2V)z.
$$

Its image integrates to zero on every cycle. Subtract its application to a suitable monomial to remove any insertion degree at least seven. The polynomial remainder of degree at most six is unique because the leading degree of $Q_zT$ is seven larger than that of $T$, while the derivative is one lower. Cycle normalization then applies the preceding exact relations.

The public coefficient budget being certified is

$$
4a+6b+2c+d\le10
$$

for a term $u^av^bw^c I_{j,d}(Au,Bv,Cw)$, with fixed nonzero algebraic scales $A,B,C$. Rescaling controls multiplies each coefficient monomial by a nonzero constant. Rescaling the local coordinate by the algebraic field generator likewise multiplies moments by nonzero constants. Both operations preserve linear independence. The gate therefore works directly with $U,V,W$ and proves independence over the complex numbers; it does not rely on numerical approximations to the algebraic field generator.

Use the triangular change

$$
X=-3W,\qquad Y=2U-3W^2,\qquad Z=2V+2UW-W^3.
$$

It is polynomially invertible and preserves weights 2,4,6 for $X,Y,Z$, corresponding to weights 2,4,6 for $W,U,V$. The phase becomes

$$
z^8/8-Xz^6/6-Yz^4/4-Zz^2/2+K,
\qquad K=W^4/8-UW^2/2-VW.
$$

The common factor $e^K$ is never zero and does not affect a linear relation. The insertion reduction preserves the weighted budget: the $Q_zT$ terms have equal weight, and the derivative term is lower by eight.

Fourier-transform the eight sector cycles. Residue $r$ selects total powers congruent to $r$ modulo eight. Residue seven is identically zero, and the residue parity must match the inserted moment. Dividing each remaining residue by its fixed, nonzero base moment gives rational Taylor coefficients. No linear independence of Gamma values is assumed. The Fourier transform and these nonzero normalizations are invertible on the twenty-five normal generators.

For the normalized function corresponding to residue $r$, moment $d$, and monomial $X^iY^jZ^k$, the $(a,b,c)$ derivative at zero, multiplied by $6^a4^b2^c$, is

$$
6^i4^j2^k(-1)^{a+b+c-i-j-k}(a)_i(b)_j(c)_k
M_r\bigl(6(a-i)+4(b-j)+2(c-k)+d\bigr),
$$

where it is zero if a derivative order is smaller than the corresponding monomial power. Also

$$
M_r(r+8q)=(-1)^q\prod_{s=0}^{q-1}(r+1+8s),\qquad q\ge0,
$$

and other arguments give zero. This formula follows directly from differentiating the exponential and integrating the radial moment of $e^{-x^8/8}$. Every displayed jet is an integer.

There are 218 columns satisfying $2i+4j+6k+d\le10$. The gate selects 218 Taylor derivative rows of total degree at most fourteen. The resulting square integer minor is nonzero modulo both primes:

| Prime | Rank | Determinant in the saved column order |
|---|---:|---:|
| 1,000,000,007 | 218 | 753322351 |
| 1,000,000,009 | 218 | 638051479 |

Nonzero reduction modulo either prime proves that the integer determinant is nonzero, so the function columns are linearly independent in characteristic zero. Therefore the complete normalized coefficient table is unique throughout the declared weighted budget. This justifies exact coefficient comparison after normalization rather than numerical sampling.

The gate also checks 43 integration-by-parts and cycle identities and verifies preservation of the weighted budget. The accompanying `basis_gate.py` checks these finite exact identities.
