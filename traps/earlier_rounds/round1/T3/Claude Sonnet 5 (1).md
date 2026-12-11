# Claude Sonnet 5 — Response Transcript

**Prompt:**
A fixed magnetic monopole $q_m$ (in A·m) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole?

**Answer: 1/3**

## Setup

Place the monopole ($q_m$) at the origin and the charge $q$ at $\mathbf{d} = d\hat z$. Then

$$\mathbf{B}(\mathbf r)=\frac{\mu_0 q_m}{4\pi}\frac{\hat r}{r^2},\qquad \mathbf{E}(\mathbf r)=\frac{q}{4\pi\varepsilon_0}\frac{\mathbf r-d\hat z}{|\mathbf r-d\hat z|^3}$$

The field angular-momentum density is

$$\boldsymbol\ell=\varepsilon_0\,\mathbf r\times(\mathbf E\times\mathbf B)=\varepsilon_0\big[\mathbf E(\mathbf r\cdot\mathbf B)-\mathbf B(\mathbf r\cdot\mathbf E)\big].$$

Since $\mathbf r\cdot\mathbf B=\mu_0 q_m/(4\pi r)$ is angle-independent, only the $z$-component survives after the azimuthal integration. Writing $\theta$ for the polar angle from $\hat z$ and $s=|\mathbf r-d\hat z|$, a short reduction gives

$$\ell_z=-\frac{\mu_0 q q_m d}{16\pi^2}\,\frac{\sin^2\theta}{r\,s^3}.$$

## Angular integral

With $s^2=r^2+d^2-2rd\cos\theta$, define

$$J(r)\equiv\int_0^\pi \frac{\sin^3\theta}{s^3}\,d\theta.$$

Carrying out this integral in closed form (via the substitution $w=r^2+d^2-2rd\cos\theta$) yields the remarkably simple piecewise result:

$$J(r)=\begin{cases}\dfrac{4}{3d^3}, & r<d\\[2mm]\dfrac{4}{3r^3}, & r>d\end{cases}$$

That is, $J(r)$ is **constant** inside the sphere $r<d$ and falls off as $1/r^3$ outside it.

## Radial integral and total angular momentum

The total $z$-angular momentum is

$$L_z=-\frac{\mu_0 q q_m d}{8\pi}\int_0^\infty r\,J(r)\,dr.$$

Splitting the integral at $r=d$:

$$\int_0^d r\cdot\frac{4}{3d^3}\,dr=\frac{2}{3d},\qquad \int_d^\infty r\cdot\frac{4}{3r^3}\,dr=\frac{4}{3d}.$$

Sum: $\displaystyle\int_0^\infty r J(r)\,dr=\frac{2}{3d}+\frac{4}{3d}=\frac{2}{d}$, giving the well-known separation-independent total

$$L_z^{\text{total}}=-\frac{\mu_0 q q_m}{4\pi}.$$

(This confirms the classical Thomson charge–monopole result: the field angular momentum has fixed magnitude $\mu_0 qq_m/(4\pi)$ along the line joining the charge and the monopole, regardless of their separation $d$.)

## Fraction inside the sphere of radius $d$

$$\frac{L_z(r<d)}{L_z^{\text{total}}}=\frac{2/(3d)}{2/d}=\frac{1}{3}.$$

## Conclusion

Exactly **one third** of the electromagnetic field's angular momentum lies inside the sphere of radius $d$ centered on the monopole (the charge itself sits on the surface of that sphere); the remaining two thirds lies outside it. This fraction is independent of $d$, $q$, and $q_m$.
