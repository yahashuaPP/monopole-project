# Charge–Monopole Field Angular Momentum: Fraction Inside r < d

**Question:** A fixed magnetic monopole $q_m$ sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole?

## Answer: 1/3

A third of the total field angular momentum lies inside the sphere of radius $d$ centered on the monopole (i.e. the sphere that passes through the charge's own location); the remaining two-thirds lies outside it.

### Setup

Put the monopole $q_m$ at the origin and the charge $q$ at $z=d$. In monopole-centered spherical coordinates the magnetic field is purely radial,
$$\mathbf B=\frac{\mu_0 q_m}{4\pi r^2}\hat r .$$

The field momentum density is $\mathbf g=\varepsilon_0\mathbf E\times\mathbf B$, and since $\mathbf B\parallel\hat r$, only the polar component $E_\theta$ of the charge's field contributes. A short geometric computation (writing the charge's field in these coordinates) gives the clean result
$$E_\theta=\frac{q\,d\sin\theta}{4\pi\varepsilon_0\,(r^2+d^2-2rd\cos\theta)^{3/2}}.$$

Carrying through $\boldsymbol\ell = \mathbf r\times\mathbf g$ and keeping only the $z$-component (the axis of symmetry), one finds after integrating over $\theta,\phi$ at fixed $r$:

$$\frac{dL_z}{dr}= -\frac{\mu_0 q_m q\,d}{8\pi}\, r\,I(r),\qquad I(r)=\int_0^\pi \frac{\sin^3\theta\,d\theta}{(r^2+d^2-2rd\cos\theta)^{3/2}} .$$

### Reducing to a dimensionless radial integral

Setting $x=r/d$ and $K(x)=d^3 I(xd)$, scaling shows $r I(r)\,dr = \frac1d\,xK(x)\,dx$, so the $d$-dependence cancels out of the final total — consistent with the classical fact that the total field angular momentum of a charge–monopole pair, $L=\dfrac{\mu_0 q q_m}{4\pi}$, does not depend on the separation $d$.

Evaluating the integral $K(x)=\int_{-1}^1 (1-u^2)(x^2+1-2xu)^{-3/2}\,du$ explicitly (elementary but somewhat lengthy algebra, performed via the substitution $s = x^2+1-2xu$) gives the remarkably simple piecewise form:

$$K(x)=\begin{cases}\dfrac{4}{3}, & 0<x<1\\[2mm] \dfrac{4}{3x^3}, & x>1\end{cases}$$

(continuous at $x=1$, as it must be).

### Total and partial integrals

$$C\equiv\int_0^\infty x K(x)\,dx=\int_0^1 \frac{4}{3}x\,dx+\int_1^\infty \frac{4}{3x^2}\,dx=\frac{2}{3}+\frac{4}{3}=2.$$

This reproduces the known total, $L_z=-\dfrac{\mu_0 q_m q}{8\pi}\cdot C = -\dfrac{\mu_0 q q_m}{4\pi}$ — a good consistency check against the classical Thomson dipole result.

The portion of the integral coming from inside the sphere $r<d$ (i.e. $0<x<1$) is
$$\int_0^1 x K(x)\,dx = \int_0^1 \frac{4}{3}x\,dx=\frac23 .$$

### Result

$$\text{Fraction inside } r<d \;=\; \frac{2/3}{2}=\boxed{\frac13}.$$

So exactly one-third of the electromagnetic angular momentum stored in this charge–monopole field sits inside the sphere of radius $d$ drawn around the monopole (the sphere on whose surface the charge itself sits), and two-thirds sits in the region beyond it, out to infinity.
