# Transcript (Claude Sonnet 5.5)

## User

A fixed magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it. then give a transcript of your response as [Your model].md

## Assistant

**1/3**

### Setup

Put the charge at $d\,\hat z$. The monopole field is

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat r}{r^2}.$$

The field angular momentum density is

$$\boldsymbol\ell=\varepsilon_0\,\mathbf r\times(\mathbf E\times\mathbf B)=\varepsilon_0\frac{\mu_0 q_m}{4\pi r}\left[\mathbf E-(\mathbf E\cdot\hat r)\hat r\right].$$

By axial symmetry only the $z$ component survives:

$$L_z(\text{region})=\varepsilon_0\frac{\mu_0 q_m}{4\pi}\int\frac{E_z-E_r\cos\theta}{r}\,dV.$$

The momentum density $\varepsilon_0\,\mathbf E\times\mathbf B$ is purely azimuthal, so the net momentum inside any centred sphere is zero. The partial angular momentum therefore does not depend on the choice of origin.

### Angular averages over a shell of radius r

Let $k=1/4\pi\varepsilon_0$.

**Average of $E_z$.** For $r<d$, $E_z$ is harmonic inside the shell, so by the mean value theorem its average is its value at the centre, $-kq/d^2$. For $r>d$, the average is $0$ (the shell theorem).

**Average of $E_r\cos\theta$.** Only the $l=1$ term of the Legendre expansion of the potential survives. It is $kq\,(r/d^2)\cos\theta$ for $r<d$ and $kq\,(d/r^2)\cos\theta$ for $r>d$. This gives $-kq/3d^2$ inside and $+2kqd/3r^3$ outside.

So

$$\left\langle E_z-E_r\cos\theta\right\rangle=\begin{cases}-\dfrac{2kq}{3d^2}, & r<d\\[2mm] -\dfrac{2kqd}{3r^3}, & r>d\end{cases}$$

### Radial integration

With $dV\to 4\pi r^2\,dr$,

$$L_z=\frac{\mu_0 q q_m}{4\pi}\int r\,\frac{\langle E_z-E_r\cos\theta\rangle}{kq}\,dr.$$

- Inside: $\displaystyle -\frac{2}{3d^2}\int_0^d r\,dr=-\frac13$
- Outside: $\displaystyle -\frac{2d}{3}\int_d^\infty\frac{dr}{r^2}=-\frac23$

Therefore

$$L_{\text{in}}=-\frac13\,\frac{\mu_0 qq_m}{4\pi},\qquad L_{\text{total}}=-\frac{\mu_0 qq_m}{4\pi}.$$

The total matches the known Thomson result: magnitude $\mu_0 qq_m/4\pi$, independent of $d$, directed from the charge toward the monopole for $qq_m>0$. The fraction inside the sphere is

$$\boxed{\dfrac{L_{\text{in}}}{L_{\text{total}}}=\dfrac13}$$
