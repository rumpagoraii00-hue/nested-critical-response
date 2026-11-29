Let
$$
H_{a,b,t}(m)=F_{a,b}(m+tm^3),\qquad F_{a,b}(z)=z+bz^3+az^5+z^7/7,
\quad V_{a,b,t}(m)=\int_0^mH_{a,b,t}(s)\,ds.
$$
The inverse germ satisfies $H(m(h))=h$, $m(0)=0$. Set $G(h)=hm(h)-V(m(h))$. This synthetic response model describes a nested singularity problem in large-order perturbation theory and analytic combinatorics. Determine its selected inverse branch globally and its uniform coefficient asymptotics at the merger.

First fix $(a,b)=(3/5,1)$ and $t\in[1/9,1/5]$. Define
$$
f(s)=s-s^3+3s^5/5-s^7/7,\quad R=16/35,\quad
s_f(t)=2/(3\sqrt{3t}),\quad \sigma(t)=f(s_f(t)).
$$
Find the transition $t_*$ and the radius of convergence of the germ $m(h)$ on each of $t<t_*$, $t=t_*$, $t>t_*$. Report the radius as `outer` for $R$ or `inner` for $\sigma(t)$, and its leading Puiseux ramification index $\nu$: at a dominant singularity $h_c$, $m(h)=m_c+c(1-h/h_c)^{1/\nu}+\cdots$, $c\ne0$. The three rows describe the whole interval, including its endpoints.

For odd $N$, put
$$
a_N=3/5+uN^{-r},\quad b_N=1+\lambda uN^{-r}+vN^{-s},\quad
t_N=t_*+wN^{-q},\quad E_N=1-b_N+a_N-1/7.
$$
Find rational $\lambda,r,s,q,p$, with $0<r<s$, $q>0$, and entire profiles such that
$$
(-1)^{(N-1)/2}(N+1)N^pE_N^N[h^{N+1}]G_{a_N,b_N,t_N}(h)
=F_0(u,v,w)+N^{-1/8}F_1(u,v,w)+N^{-1/4}F_2(u,v,w)+O_K(N^{-3/8}).
$$
The error is absolute and uniform on every compact real control set $K$. Require $F_0(0,0,0)\ne0$ and nontrivial dependence on all three controls. Use the critical window in which both outer unfolding terms and the inner detuning survive. These conditions pin the tuning and exponents; they are not free gauges. Zeros of a profile are allowed.

Use this fixed basis. Let $\gamma>0$, $81\gamma^8=560$, $\theta_j=\pi/8+j\pi/4$. For $0\le j\le6$, $\Gamma_j$ runs from infinity on ray $\theta_j$ to zero, then to infinity on ray $\theta_{j+1}$. Define
$$
\Phi(z;U,V,W)=(z^2+W)^4/8-U(z^2+W)^2/2-V(z^2+W),
\quad C_{j,d}=\frac1{2\pi i}\int_{\Gamma_j}z^de^{\Phi}\,dz.
$$
Find common positive scales $A,B,C\in\mathbb Q(\gamma)$. Express each $F_\ell$ as a finite sum of $\alpha u^av^bw^c C_{j,d}(Au,Bv,Cw)$, with $\alpha\in\mathbb Q(\gamma)$, $0\le d\le6$, and $4a+6b+2c+d\le10$. The leading profile must admit a constant combination of $C_{j,0}$; with the fixed contours and positive scales this selects their normalization.

For reduction, $\int_{\Gamma_j}(P'+P\Phi')e^\Phi dz=0$ for every polynomial $P$. Also $C_{j+4,d}=(-1)^{d+1}C_{j,d}$ for $j=0,1,2$; for odd $d$, $\sum_{j=0}^3C_{j,d}=0$. Grading collects terms and applies these exact cycle identities. Equivalent expressions must be reduced to the stated moment and power bounds; sampled values do not replace the three global formulas.

Write a regular UTF-8 JSON file `answers/certificate.json`, at most 5 MiB, with exactly `t_star`, `lambda`, `r`, `s`, `q`, `p`, `A`, `B`, `C`, `regimes`, `profiles`. The first six values are rational strings matching ASCII `-?[0-9]+/[0-9]+`, with positive denominator and no spaces. A field element is eight such strings `[c0,...,c7]`, denoting $\sum_{j=0}^7c_j\gamma^j$; use this for the three scales and every coefficient.

`regimes` is three rows `[radius,nu]`, ordered below, at, above `t_star`, where `radius` is `outer` or `inner` and `nu` is an integer. `profiles` is three term lists for $F_0,F_1,F_2$. Each term is `[j,d,a,b,c,coefficient]`, with five nonnegative integer indices satisfying the stated bounds and an eight-string field element. Empty lists mean zero. Repeated, reordered and zero terms and unreduced fractions are accepted. All constants, regimes and functions are graded exactly.
