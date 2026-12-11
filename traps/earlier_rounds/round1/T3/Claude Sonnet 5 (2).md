# Transcript: Charge–Monopole Field Angular Momentum Fraction

**Model:** Claude Sonnet 5 (Anthropic)
**Date:** 2026-12-10

## Prompt

A fixed magnetic monopole $q_m$ (in A·m) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it.

## Answer

**1/3**

A third of the total field angular momentum lies inside the sphere $r<d$ centered on the monopole; the remaining two-thirds lies outside it.

### Setup

Put the monopole $q_m$ at the origin, giving

$$\mathbf B(\mathbf r)=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2}.$$

Put the charge $q$ at $\mathbf d = d\hat{\mathbf z}$, giving the usual Coulomb field

$$\mathbf E(\mathbf r)=\frac{q}{4\pi\varepsilon_0}\frac{\mathbf r-d\hat{\mathbf z}}{s^3},\qquad s=|\mathbf r-d\hat{\mathbf z}|.$$

The field's momentum density is $\mathbf g=\varepsilon_0\mathbf E\times\mathbf B$, and its angular momentum density is $\boldsymbol\ell = \mathbf r\times\mathbf g$.

### Reducing to one scalar integral

Because $(\mathbf r-d\hat{\mathbf z})\times\mathbf r = -d\,r\,(\hat{\mathbf z}\times\hat{\mathbf r})$, and using $\hat{\mathbf r}\times(\hat{\mathbf z}\times\hat{\mathbf r})=\hat{\mathbf z}-\cos\theta\,\hat{\mathbf r}$, only the $z$-component survives the azimuthal integration, with

$$\ell_z = -\frac{\mu_0 q q_m\, d}{16\pi^2}\,\frac{\sin^2\theta}{r\,s^3}.$$

Integrating over the volume element $r^2\sin\theta\,dr\,d\theta\,d\phi$,

$$L_z=-\frac{\mu_0 q q_m d}{8\pi}\int_0^\infty r\,I(r)\,dr,\qquad I(r)\equiv\int_0^\pi \frac{\sin^3\theta}{s^3}\,d\theta,$$

with $s^2=r^2+d^2-2rd\cos\theta$. Substituting $u=\cos\theta$ and then $w=r^2+d^2-2rdu$ turns $I(r)$ into an elementary integral between $(r-d)^2$ and $(r+d)^2$. Carrying it out (the cross terms cancel) gives the remarkably simple result

$$I(r)=\begin{cases}\dfrac{4}{3d^3}, & r<d\\[2mm] \dfrac{4}{3r^3}, & r>d\end{cases}$$

i.e. constant inside the sphere of radius $d$ and falling off as $1/r^3$ outside it (the two match at $r=d$).

### Splitting the radial integral

$$\int_0^d r\,I(r)\,dr=\int_0^d \frac{4r}{3d^3}\,dr=\frac{2}{3d},\qquad \int_d^\infty r\,I(r)\,dr=\int_d^\infty\frac{4}{3r^2}\,dr=\frac{4}{3d}.$$

Total: $\dfrac{2}{3d}+\dfrac{4}{3d}=\dfrac{2}{d}$, reproducing the classical, $d$-independent result $L_z=-\dfrac{\mu_0 q q_m}{4\pi}$ (the magnitude behind Dirac's quantization argument).

### The fraction asked for

$$\text{fraction inside }r<d=\frac{2/(3d)}{2/d}=\frac13.$$

So exactly one-third of the field's angular momentum sits in the sphere that just reaches the charge, and two-thirds sits farther out — a clean, dimensionless result independent of $q$, $q_m$, and $d$.
