# Mathematical reference: nested critical response

Private mathematical derivation for the nested response model.

## Definition and result

Define

$$
f_{a,b}(s)=s+bs^3+as^5+s^7/7,\qquad g_t(m)=m+tm^3,
\qquad h=f_{a,b}(g_t(m)).
$$

The inverse is always the germ $m(h)$ with $m(0)=0$. It exists because the response polynomial has derivative one at zero. Let $V(0)=0$, $V'(m)=f_{a,b}(g_t(m))$, and $G(h)=hm(h)-V(m(h))$. Then $G'(h)=m(h)$. Both response maps are odd, so $m$ is odd and $G$ is even.

For odd $N$, write $k=(N-1)/2$, $\epsilon=N^{-1/8}$, and

$$
a_N=\frac35+u\epsilon^4,\qquad
b_N=1+\frac53u\epsilon^4+v\epsilon^6,\qquad
t_N=\frac4{27}+w\epsilon^2,
\quad E_N=1-b_N+a_N-\frac17.
$$

The required exponents and cancellation coefficient are

$$
\lambda=\frac53,\quad r=\frac12,\quad s=\frac34,
\quad q=\frac14,\quad p=\frac98.
$$

Let $\gamma>0$ satisfy $81\gamma^8=560$, and set

$$
A=\frac{45}{32}\gamma^4,\qquad
B=\frac{81}{128}\gamma^6,\qquad
C=\frac{81}{16}\gamma^2,
\qquad (U,V,W)=(Au,Bv,Cw).
$$

In this reference, the middle canonical control $V$ is not the potential $V(m)$; each occurrence is distinguished by its arguments.

Put

$$
S=z^2+W,\qquad \Phi(z;U,V,W)=\frac{S^4}{8}-\frac{US^2}{2}-VS.
$$

The selected contour $\mathcal P$ comes from infinity at angle $9\pi/8$, runs to zero, and goes to infinity at angle $7\pi/8$. Define

$$
P_d(U,V,W)=\frac1{2\pi i}\int_{\mathcal P}z^d e^{\Phi(z;U,V,W)}\,dz.
$$

These are entire functions of the three controls. The negative octic leading term on both rays dominates all control-dependent terms on compact sets.

The answer is

$$
(-1)^k(N+1)N^{9/8}E_N^N[h^{N+1}]G(h)
=F_0(u,v,w)+\epsilon F_1(u,v,w)+\epsilon^2F_2(u,v,w)
+O_K(\epsilon^3),
$$

where the error is absolute and uniform on every compact real control set, and

$$
F_0=\frac2\gamma P_0,\qquad F_1=-\frac4{9\gamma^2}P_1,
$$

$$
F_2=\frac2{\gamma^3}(R_0P_0+R_2P_2+R_4P_4+R_6P_6),
$$

with all moments evaluated at $(Au,Bv,Cw)$, and

$$
R_0=\frac{W(70UW^2+75VW-27W^4-6)}{45},
$$
$$
R_2=\frac{306UW^2+126VW-243W^4+53}{135},
$$
$$
R_4=\frac{16UW+7V-27W^3}{15},\qquad
R_6=\frac{16U-27W^2}{45}.
$$

The largest ordinary control degree in the answer is five. The public bound is $4a+6b+2c+d\le10$ for a control monomial $u^av^bw^c$ multiplying moment d. All terms above satisfy it. The second-correction insertions have total weights two and ten under $\operatorname{wt}(U,V,W,z)=(4,6,2,1)$.

## Exact coefficient identities

Rotate $m=iy$, $h=i\zeta$, and write

$$
H_{a,b}(s)=s-bs^3+as^5-s^7/7,
\qquad J_t(y)=y-ty^3.
$$

Let $M(\zeta)$ be the inverse of $H_{a,b}(J_t(y))$ from zero. The parity factor satisfies

$$
[h^N]m(h)=(-1)^k[\zeta^N]M(\zeta).
$$

Lagrange inversion gives the exact contour identity

$$
N[\zeta^N]M(\zeta)
=\frac1{2\pi i}\oint\frac{dy}{H_{a,b}(J_t(y))^N}.
$$

There is no varying amplitude in this y-plane integral. A Jacobian appears only when making the linear local change of coordinate.

There is also an exact finite recurrence. Put

$$
Q_t(x)=(1-tx)\left[1-bx(1-tx)^2+ax^2(1-tx)^4
-\frac17x^3(1-tx)^6\right].
$$

Then

$$
[h^{N+1}]G(h)=\frac{(-1)^k}{N(N+1)}[x^k]Q_t(x)^{-N}.
$$

For $Q_t(x)=1+\sum_{j=1}^{10}q_jx^j$ and $Q_t(x)^{-N}=\sum c_nx^n$,

$$
c_0=1,\qquad c_n=-\frac1n\sum_{j=1}^{\min(n,10)}
q_j\{n+(N-1)j\}c_{n-j}.
$$

This follows by differentiating the power, $Q_tY'+NQ_t'Y=0$. It has constant recurrence width. Numerical precision remains a separate issue from the number of arithmetic operations.

An independent composition route uses the cubic inverse series and the degree-three outer recurrence:

$$
N[\zeta^N]M(\zeta)
=\sum_{l=0}^{k}t^l\binom{3l}{l}
[x^{k-l}](1-bx+ax^2-x^3/7)^{-N}.
$$

The cubic inverse coefficient $t^l\binom{3l}{l}/(2l+1)$ loses its denominator against the factor $2l+1$ in outer Lagrange inversion. Thus this cross-check does not reuse the expanded degree-ten response polynomial.

## Complete selected-sheet classification on the fixed interval

In this section the outer parameters are exactly $(a,b)=(3/5,1)$, while $t$ ranges over the entire closed interval $[1/9,1/5]$. Let

$$
H(s)=s-s^3+\frac35s^5-\frac17s^7,
\quad H'(s)=(1-s^2)^3,
\quad R=H(1)=\frac{16}{35},
$$

$$
t_* =\frac4{27},\qquad
\eta(t)=\frac2{3\sqrt{3t}},\qquad \sigma(t)=H(\eta(t)).
$$

Every finite critical value of the composite polynomial is in the list

$$
\{iR,-iR,i\sigma(t),-i\sigma(t)\}
$$

in the original h-plane. Indeed, the derivative in the rotated coordinate is

$$
\frac{d}{dy}H(J_t(y))=(1-J_t(y)^2)^3(1-3ty^2).
$$

The first factor gives $J_t(y)=\pm1$, whose images are $\pm R$. The second gives the inner folds, whose inner images are $\pm\eta$, and whose composite images are $\pm\sigma$. Polynomial maps have no finite asymptotic values. This is the entire finite branch-value list, including critical points on other inverse sheets.

For the specified interval,

$$
\frac{2\sqrt{15}}9\le\eta(t)\le\frac{2\sqrt3}3.
$$

In particular $\sigma(t)>0$. One exact bound is obtained from

$$
H(\eta)=\eta Q(\eta^2),\qquad
Q(x)=1-x+3x^2/5-x^3/7.
$$

The derivative $Q'(x)=-1+6x/5-3x^2/7$ is negative for every real x, because its discriminant is negative and its leading coefficient is negative. Since $\eta^2\le4/3$,

$$
Q(\eta^2)\ge Q(4/3)=\frac{373}{945}>0.
$$

Also $\sigma<R$ whenever $t\ne t_*$, because H increases strictly on $(0,1)$ and decreases strictly on $(1,\infty)$. Equality holds exactly at $\eta=1$, equivalently $t=t_*$.

If $t>t_*$, then $\eta<1$. The inverse of H from zero increases along the positive real axis to $\eta$ at $\zeta=\sigma$. The origin inverse of the inner cubic reaches its simple fold there. The outer derivative $H'(\eta)$ is nonzero, so the resulting inverse has a nonzero square-root term. There is no branch value inside $|\zeta|<\sigma$, so the origin inverse is analytic throughout that disk by the covering property of a polynomial. Both boundary values $\pm\sigma$ are actual singularities. The exact radius is $\sigma$, the local fractional exponent is $1/2$, and the odd inverse-coefficient power is $N^{-3/2}$.

If $t<t_*$, then $\eta>1$. The apparently closer pair $\pm\sigma$ is regular on the selected sheet. A global argument, not just a real-path calculation, is needed here. Let S be the origin inverse of H on $D_R=\{|\zeta|<R\}$. The only finite critical values of H are $\pm R$, so this inverse exists throughout the disk. It is univalent: $H(S(\zeta))=\zeta$. Its image $\Omega=S(D_R)$ is simply connected.

The points $\pm\eta$ do not belong to $\Omega$. If, for example, $S(\zeta)=\eta$, then necessarily $\zeta=H(\eta)=\sigma$. But the real origin branch has $S(\sigma)\in(0,1)$, not $\eta>1$. Oddness gives the other sign. The only critical values of the cubic J_t are $\pm\eta$. Therefore the origin inverse of J_t lifts analytically throughout the simply connected domain $\Omega$. Its composition with S proves that the selected composite inverse is analytic on all of $D_R$, including at $\pm\sigma$.

At $\zeta=R$, S has a nonzero fourth-root term approaching s=1. Since $1<\eta$, the selected cubic inverse is regular at s=1, with nonzero derivative. Thus the composite retains a nonzero fourth-root term. The exact radius is R, the local fractional exponent is $1/4$, and the odd inverse-coefficient power is $N^{-5/4}$.

If $t=t_*$, the same disk argument applies up to its boundary, and both local ramification factors collide. The identities

$$
J_{4/27}(3/2+q)-1=-\frac23q^2-\frac4{27}q^3,
$$
$$
H(1+s)=R-2s^4-\frac{12}{5}s^5-s^6-\frac17s^7
$$

give

$$
H(J_{4/27}(3/2+q))=R-\frac{32}{81}q^8+O(q^9).
$$

The selected inverse has an eighth-root term, with exact radius R, local fractional exponent $1/8$, and odd inverse-coefficient power $N^{-9/8}$.

In each case the two signs are the only singularities on the relevant circle. Their contributions add on odd indices after the stated parity normalization; the nonzero local coefficient has the same sign on the rotated positive branch. The Legendre coefficient has the additional factor $(N+1)^{-1}$. The classification is valid at the endpoints of the specified t interval as well as near the merger.

Two rational diagnostic points make the wrong-sheet issue explicit:

$$
\eta=9/10:\quad t=400/2187,\quad
\sigma=31987611/70000000<R,
$$

where $\sigma$ is dominant, and

$$
\eta=11/10:\quad t=400/3267,\quad
\sigma=31984249/70000000<R,
$$

where $\sigma$ is regular on the selected sheet and the actual radius remains R. Both t values lie in the declared interval. Selecting the smallest critical-value modulus fails on the second point.

## Scaling and normalization

At the central point, the selected inverse reaches $y=3/2$ at $\zeta=R$. The exact composite expansion starts

$$
H(J_{4/27}(3/2+q))
=R-\frac{32}{81}q^8-\frac{256}{729}q^9
+\frac{2176}{10935}q^{10}+O(q^{11}).
$$

The degree-eight leading term forces $q=O(N^{-1/8})$. The inner argument moves by order $q^2$, so a nontrivial inner detuning must have order $N^{-1/4}$.

Write the inner argument as $1+d$, with $d=O(\epsilon^2)$. An outer parameter change along $a=3/5+uN^{-r}$, $b=1+\lambda uN^{-r}+vN^{-s}$ gives a linear change in d proportional to $(5-3\lambda)uN^{-r}d$. To retain the independent quadratic unfolding with the smaller exponent r, this term must vanish. It forces $\lambda=5/3$. The remaining u-term is $5uN^{-r}d^2$, while the v-term is $-3vN^{-s}d$. Multiplication by N forces $r=1/2$ and $s=3/4$. A larger exponent loses the relevant control; a smaller one produces an unbounded phase under the stated moving normalization.

Lagrange inversion contributes N^{-1}, and the local contour contributes N^{-1/8}. Thus the inverse-coefficient exponent, and hence the p in the Legendre normalization with its explicit N+1 factor, is $p=9/8$.

The moving normalization is

$$
E_N=R-\frac23u\epsilon^4-v\epsilon^6.
$$

It is positive for all sufficiently large N, uniformly on each compact real control set. Replacing E_N by R leaves exponential drift and is not an equivalent normalization. The constant term of $\Phi(z;U,V,W)$ must likewise remain in the canonical integral; removing it changes the required entire profiles.

The local coordinate $y=3/2+\epsilon z/\gamma$, with $\gamma^8=560/81$, normalizes the leading z^8 coefficient to 1/8. Direct coefficient matching gives the positive scales A,B,C already stated. The positive real root and scale signs exclude rotations of z that would reverse or complexify the declared real control scales.

## Uniqueness of the three positive scales

The finite basis certificate below proves independence after the scales are fixed. Their uniqueness follows from differential identities and does not assume a particular leading cycle.

Let Y(u,v,w) be any leading constant combination of the declared zero-insertion cycles at scales (A,B,C). At w=0, integration by parts applied to $ze^\Phi$ gives

$$
Y_{vvvv}=2AB^2uY_{vv}-2B^4vY_v-B^4Y.
$$

Suppose another positive scale triple represents the same nonzero entire leading function. At u=v=w=0 the equation reads $Y_{vvvv}(0)=-B^4Y(0)$. The required $Y(0)\ne0$ fixes B^4, and positivity fixes B. Subtracting the two equations at general u,v and w=0 then gives $(A-A')uY_{vv}=0$. The function $Y_{vv}$ cannot vanish identically on this plane: otherwise Y would be affine in v there, and substitution in the displayed differential equation would force that affine function to vanish identically, contradicting Y(0) nonzero. Therefore A is fixed.

For every constant cycle combination, differentiation of the defining integral gives

$$
\partial_W C_{j,0}=-\tfrac12\partial_V^3 C_{j,0}
+U\partial_V C_{j,0}-VC_{j,0}.
$$

Consequently

$$
Y_w=C\left[-\frac{Y_{vvv}}{2B^3}+\frac{Au}{B}Y_v-BvY\right].
$$

Once A and B are fixed, two representations with different C would force the bracket, and therefore Y_w, to vanish identically. The required nontrivial dependence on w excludes that case. Hence C is fixed as well. This establishes scale uniqueness for the full leading-profile class allowed by the prompt.

## Local phase calculation

The inner argument satisfies

$$
J_{t_N}(y)-1=\epsilon^2d_2+\epsilon^3d_3+\epsilon^4d_4+O_K(\epsilon^5),
$$

where

$$
d_2=-\frac{2}{3\gamma^2}(z^2+W),\qquad
d_3=-\frac{4}{27\gamma^3}z(z^2+9W),\qquad
d_4=-\frac{8}{9\gamma^4}Wz^2.
$$

Let

$$
g(S)=\frac{S^3}{2}-US-V.
$$

Expanding the exact composed polynomial and the exact E_N gives

$$
N\log\frac{E_N}{H_{a_N,b_N}(J_{t_N}(y))}
=\Phi+\epsilon Q_1+\epsilon^2Q_2+O_K(\epsilon^3),
$$

in local bounded z sets, where

$$
Q_1=\frac{2}{9\gamma}z(z^2+9W)g(S)
=\frac{z^2+9W}{9\gamma}\Phi_z,
$$

$$
\gamma^2Q_2=
\frac43Wz^2g(S)
+\frac{2}{81}z^2(z^2+9W)^2g'(S)
-\frac1{10}S^5+\frac59US^3+\frac23VS^2.
$$

The expansion of the exponential, rather than of the phase alone, uses the second insertion $Q_2+Q_1^2/2$. The linear local coordinate contributes only the constant Jacobian $\epsilon/\gamma$.

Integration by parts gives

$$
\int Q_1e^\Phi\,dz=-\frac2{9\gamma}\int ze^\Phi\,dz.
$$

Reducing $Q_2+Q_1^2/2$ by the polynomial total-derivative operator below gives $\gamma^{-2}\sum_{d=0,2,4,6}R_dz^d$. Combining the conjugate critical clusters supplies the prefactor $2/\gamma$, yielding the three reported profiles.

An independent check comes from the inverse of the inner cubic at its fold. Let $a_f=\sqrt{3t}$, let $y_f=(3t)^{-1/2}$, and write $r_f=\sqrt{\eta-s}$. Solving

$$
a_f(y-y_f)^2+t(y-y_f)^3=r_f^2
$$

gives

$$
y-y_f=-a_f^{-1/2}r_f-\frac{t}{2a_f^2}r_f^2+O(r_f^3)
=-a_f^{-1/2}r_f-\frac16r_f^2+O(r_f^3).
$$

The analytic linear contribution is s/6 plus a coefficient-irrelevant constant. Consequently F_1 is the leading quartic response profile of the predecessor divided by six; as a function it is independent of w. The octic moment expression reproduces this cancellation. It is a substantive independent check on the derived first correction, not evidence that a larger polynomial degree alone guarantees difficulty.

## Selected cycle and global continuation

At the central parameters, the selected rotated inverse increases from zero to y=3/2 as $\zeta$ increases to R. Thus

$$
y-3/2=-\left(\frac{81R}{32}\right)^{1/8}
(1-\zeta/R)^{1/8}+\cdots.
$$

On the two lips of the outward cut from R, the selected local root has arguments 7pi/8 and 9pi/8. The coefficient contour enters from the lower-left ray and exits on the upper-left ray. Therefore it is $-\Gamma_3$ in the stated adjacent-ray convention, not an arbitrary octic cycle. The corresponding cluster at -R contributes equally for odd N; the combined multiplier is exactly 2/gamma.

Other preimages of the same critical value do not create another contribution on the selected sheet. At the central point,

$$
J_{4/27}(y)-1=-\frac4{27}(y-3/2)^2(y+3).
$$

The remote preimage y=-3 is separated from the selected preimage y=3/2. At the opposite critical value the signs reverse. The full derivative degree is twenty: the selected pair has multiplicity seven each, and the remote pair has multiplicity three each. The count 7+7+3+3=20 accounts for every critical preimage.

For bounded scaled controls, the three outer critical arguments near each of +1 and -1 move by O_K(epsilon^2). Their critical values are $\pm E_N+O_K(\epsilon^8)$. The two inner folds have arguments $\pm1+O_K(\epsilon^2)$, and substitution in the detuned outer map gives the same critical-value bound. Hence all finite critical values remain in the two clusters $\pm E_N+O_K(N^{-1})$.

The seven critical preimages near each selected point stay in its fixed small neighborhood. Six come from the three outer critical arguments and their two nearby inner preimages; the remaining one is the inner fold. The remote preimages stay outside these selected neighborhoods. This separation persists uniformly on bounded control sets for sufficiently large N.

More explicitly, choose disjoint small y-disks about 3/2 and -3. For zeta in a sufficiently small fixed neighborhood of R, the equation H(J(y))=zeta has eight roots counted with multiplicity in the first disk and four in the second. Rouche's theorem preserves these counts under the scaled parameter perturbations, uniformly once N is large. The selected inverse entering this value neighborhood from the origin belongs to the eight-root component, as its central limit approaches 3/2. Its continuations along both lips of the local cut remain in that component. They cannot reach the four-root component without crossing the boundary of the chosen preimage disks, which the root-count separation excludes. The same argument at -R separates the selected disk about -3/2 from the remote disk about 3.

Thus the remote same-height critical points have exactly zero contour coefficients on the selected inverse sheet. They are not being discarded as exponentially smaller saddle contributions. Sorting by phase height alone would incorrectly include them.

Choose fixed, disjoint neighborhoods of the two central critical values and of the corresponding selected preimages. Outside the value neighborhoods, continue the origin inverse on a slit disk of radius larger than R. The central polynomial is an unramified cover there, so its chosen branch continues under small coefficient changes. Properness bounds all continued inverse values on the compact outer pieces. Within each value neighborhood the selected local inverse roots remain in the matching selected preimage neighborhood; they cannot move to the separated remote preimages.

Deform the coefficient contour in the zeta-plane first, keeping these sheet labels, and then pull its local pieces back to y. The integrand $H_{a,b}(J_t(y))^{-N}$ has no poles in the selected neighborhoods, because its response values there stay near the nonzero values $\pm R$. Its local contour may therefore be deformed to the fixed octic rays with short boundary connectors. Stokes changes among individual local saddles change their separate steepest-descent representation, but not this transported total contour class.

## Uniform error bound

The outer coefficient pieces can be chosen with modulus at least R+delta for a fixed positive delta. Since E_N tends uniformly to R on compact control sets, their normalized contribution is exponentially small. The local contour connectors may be chosen in the same decreasing-phase sectors and are absorbed into this estimate or the local tail bound.

On sufficiently short fixed portions of the selected rays, the central real phase decreases as a negative constant times $|y-3/2|^8$. Under bounded scaled controls, after the change of coordinate, the complete integrand is bounded by a constant times

$$
\exp\{-c|z|^8+C_K|z|^6+C_K|z|^4+C_K|z|^2+C_K\}.
$$

Higher local terms such as epsilon z^9 are absorbed by the negative eighth-degree term when the original local neighborhood is fixed sufficiently small. The lower-degree unfolding terms have bounded coefficients on K.

For an explicit cutoff, take $|z|\le N^{1/200}$. Then $\epsilon|z|^9\to0$. Taylor expansion of the exact phase through order epsilon^2, followed by the exponential expansion, has an error bounded by epsilon^3 times a fixed polynomial in |z| times the displayed integrable octic bound. The highest pure-z degree from cubing the first correction is twenty-seven; it causes no problem under the integrable bound. Its integral is O_K(epsilon^3).

Outside the cutoff and before the fixed local endpoints, the negative eighth-degree term dominates, giving a remainder smaller than every power of N^{-1}. Extending the canonical rays to infinity has the same bound. The two local expansions and the exponentially small outer contribution therefore establish the stated absolute O_K(N^{-3/8}) error. Zeros of a leading profile do not invalidate an absolute expansion.

## Algebraic field and expression equivalence

The polynomial $81X^8-560$ is irreducible over the rationals by Eisenstein at seven. Thus the field representation by the eight coordinates $1,\gamma,\ldots,\gamma^7$ is exact and unique after rational normalization. Equivalent fractions must be accepted.

Let $C_{j,d}$ be the moment integral on the adjacent ray cycle $\Gamma_j$, j=0,...,7. The phase is even, so

$$
C_{j+4,d}=(-1)^{d+1}C_{j,d},\qquad
\sum_{j=0}^7 C_{j,d}=0.
$$

For even d, cycles 0,...,3 suffice. For odd d, the sum over those four cycles is zero, so cycles 0,...,2 suffice. The selected moments satisfy

$$
P_{2l}=-C_{3,2l},\qquad P_1=C_{0,1}+C_{1,1}+C_{2,1}.
$$

These relations are mathematical equivalences. The unreduced seven-cycle coefficient table is not a unique representation.

The phase derivative is

$$
\Phi_z=z^7+3Wz^5+(3W^2-2U)z^3+(W^3-2UW-2V)z.
$$

For any polynomial T, the contour integral of $(T'+\Phi_zT)e^\Phi$ vanishes. Reduction of a polynomial insertion subtracts this operator applied to its leading monomial divided by z^7, until its z-degree is at most six. The remainder is unique: a nonzero polynomial T gives a total derivative with leading degree deg(T)+7, which cannot cancel against T'. Therefore no nonzero image of this operator has degree below seven. The moments obey, for n>=7,

$$
M_n=-(n-7)M_{n-8}-3WM_{n-2}-(3W^2-2U)M_{n-4}
-(W^3-2UW-2V)M_{n-6},
$$

omitting the first term at n=7. Apply the cycle relations after moment reduction. Repeated terms, scaled equations and other redundant encodings must not change the result.

Polynomial-remainder uniqueness alone does not prove that one particular family of contour functions has no further relations. A separate exact Taylor-jet rank certificate establishes independence throughout the actual accepted space

$$
4a+6b+2c+d\le10,
$$

including the moment degree d. The twenty-five cycle/moment generators have different coefficient budgets according to their moment degree.

The invertible triangular change

$$
X=-3W,\qquad Y=2U-3W^2,\qquad Z=2V+2UW-W^3
$$

preserves weights $\operatorname{wt}(X,Y,Z)=(2,4,6)$ and converts the phase to

$$
z^8/8-Xz^6/6-Yz^4/4-Zz^2/2+K(U,V,W).
$$

The common nonzero factor exp(K) does not affect relations. A discrete Fourier change of the sector cycles separates moment residues modulo eight. Residue seven vanishes, and the other residues have the parity of the inserted moment. After nonzero column rescalings by their base residue moments, the Taylor jets are integers. For a normalized column indexed by residue r, moment d and coefficient monomial $X^iY^jZ^k$, its derivative row $(a,b,c)$, multiplied by $6^a4^b2^c$, is

$$
6^i4^j2^k(-1)^{a+b+c-i-j-k}(a)_i(b)_j(c)_k
M_r\bigl(6(a-i)+4(b-j)+2(c-k)+d\bigr).
$$

It is zero if any derivative order is below the corresponding monomial power. Here

$$
M_r(r+8l)=(-1)^l\prod_{j=0}^{l-1}(r+1+8j),\qquad l\ge0,
$$

and other moment arguments give zero. This is the radial moment formula and its Gamma recurrence; it assumes no independence of different Gamma values.

There are exactly 218 columns satisfying $2i+4j+6k+d\le10$. The self-contained gate constructs its own Taylor matrix and selects 218 rows of total derivative degree at most fourteen. The resulting square integer minor is nonzero modulo both 1000000007 and 1000000009, with determinants 753322351 and 638051479 in the saved column order. A nonzero modular minor proves a nonzero characteristic-zero minor. The invertible Fourier and scale changes preserve rank over the complex numbers, and hence over the stated coefficient field. Therefore the complete normalized coefficient table is unique throughout the public accepted space.

The gate also checks 43 integration-by-parts and cycle identities and preservation of the weighted bound. Its implementation and detailed mathematical explanation are in `proofs/basis_gate.py` and `proofs/basis-independence.md`. This is a proof of independence for the actual 218-function space, not an extrapolation from a smaller set of numerical samples.

## Independent checks

The full composition expansion and exact total-derivative reductions were computed independently in `proofs/check_expansion.py`. At zero controls they give

$$
Q_1=\frac{z^9}{9\gamma},\qquad
Q_2+Q_1^2/2=-\frac{17z^{10}}{270\gamma^2}+\frac{z^{18}}{162\gamma^2}.
$$

Using $M_9=-2M_1$, $M_{10}=-3M_2$ and $M_{18}=33M_2$,

$$
F_0(0)=0.23365518254727346857,
\quad F_1(0)=0.04702084658854583696,
\quad F_2(0)=0.07226798871238772899.
$$

The finite coefficient route from the full degree-ten polynomial, the separate cubic-composition convolution, and direct octic-ray quadrature are distinct numerical consistency checks. Their recorded results support the reference but do not replace the uniform proof. The exact symbolic expansion, total-derivative reductions and finite-dimensional independence certificate are separate checks on the formulas and their canonical representation.
