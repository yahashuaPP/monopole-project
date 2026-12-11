# Transcript: Angular momentum fraction for a charge–monopole system

**Prompt:**

> A fixed magnetic monopole $q_m$ (in A·m) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it.

**Answer: 1/3**

## Justification

**Setup.** Place the monopole $q_m$ at the origin, so its field is purely radial there:
$$\mathbf{B}(\mathbf r)=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2}.$$
The charge $q$ sits at $d\hat{\mathbf z}$, with Coulomb field
$$\mathbf E(\mathbf r)=\frac{q}{4\pi\varepsilon_0}\frac{\mathbf r-d\hat{\mathbf z}}{|\mathbf r-d\hat{\mathbf z}|^3}.$$

**Momentum density.** The field's linear momentum density is $\mathbf g=\varepsilon_0\mathbf E\times\mathbf B$. Because $\mathbf B\parallel\hat{\mathbf r}$ (radial from the monopole), the vector identity
$$\mathbf r\times(\mathbf E\times\hat{\mathbf r})=\mathbf E\,r-\hat{\mathbf r}(\mathbf r\cdot\mathbf E)$$
together with $\hat{\mathbf z}\times\hat{\mathbf r}=\sin\theta\,\hat{\boldsymbol\varphi}$ (θ measured from the monopole–charge axis) shows the angular-momentum density $\boldsymbol\ell=\mathbf r\times\mathbf g$ reduces, after extracting the $z$-component, to
$$\ell_z=-\frac{q\mu_0q_m\,d\sin^2\theta}{16\pi^2\, r\, s^3},\qquad s^2=r^2+d^2-2rd\cos\theta,$$
where $s$ is the distance from the field point to the charge.

**Angular (θ) integral.** Define
$$I(r)=\int_0^\pi\frac{\sin^3\theta}{s^3}\,d\theta.$$
Substituting $u=\cos\theta$, writing $s^{-3}=(2/k)\,\partial_u\!\left[(c-ku)^{-1/2}\right]$ with $c=r^2+d^2,\ k=2rd$, and integrating by parts twice (the boundary terms vanish because the factor $(1-u^2)$ is zero at $u=\pm1$) gives the closed form
$$I(r)=
\begin{cases}
\dfrac{4}{3d^3}, & r<d\\[6pt]
\dfrac{4}{3r^3}, & r>d,
\end{cases}$$
which is continuous at $r=d$, as required.

**Radial integral and total angular momentum.** The $z$-component of the total field angular momentum is
$$L_z=-\frac{q\mu_0q_m d}{8\pi}\int_0^\infty r\,I(r)\,dr.$$
Splitting the integral at $r=d$:
$$\int_0^d r\,I(r)\,dr=\int_0^d\frac{4r}{3d^3}\,dr=\frac{2}{3d},\qquad
\int_d^\infty r\,I(r)\,dr=\int_d^\infty\frac{4}{3r^2}\,dr=\frac{4}{3d}.$$
Adding these gives $\int_0^\infty r\,I(r)\,dr=2/d$, so
$$L_z=-\frac{q\mu_0q_m d}{8\pi}\cdot\frac2d=-\frac{\mu_0 q q_m}{4\pi}.$$
This reproduces the classic Thomson/Griffiths result: the total electromagnetic angular momentum of a static charge–monopole pair is $\mu_0 qq_m/4\pi$, directed along the line joining them, and remarkably **independent of the separation $d$**.

**Fraction inside the sphere of radius $d$.** The contribution from $r<d$ (the sphere centered on the monopole whose surface passes through the charge) relative to the whole is
$$\frac{\displaystyle\int_0^d r\,I(r)\,dr}{\displaystyle\int_0^\infty r\,I(r)\,dr}=\frac{2/(3d)}{2/d}=\frac13.$$

So **exactly 1/3** of the field's angular momentum lies inside that sphere (the monopole's side), and **2/3** lies outside it (the charge's side and beyond). This ratio is scale-invariant — it is the pure number $1/3$ for every value of $d$, since $d$ cancels completely in the final ratio.

---
*Model: Claude Sonnet 5 (claude-sonnet-5), Anthropic.*
