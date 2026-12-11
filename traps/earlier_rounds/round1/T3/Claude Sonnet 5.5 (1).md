# Claude Sonnet 5.5: response transcript

## Question

A fixed magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it.

## Answer

**1/3**

### Setup

Put the charge at $d\,\hat z$. The monopole field is

$$\mathbf B=\frac{\mu_0 q_m}{4\pi r^2}\hat r .$$

The field angular momentum density is $\mathbf r\times\varepsilon_0(\mathbf E\times\mathbf B)$. Since $\mathbf B$ is radial,

$$\mathbf r\times(\mathbf E\times\mathbf B)=\mathbf E\,(\mathbf r\cdot\mathbf B)-\mathbf B\,(\mathbf r\cdot\mathbf E)=\frac{\mu_0 q_m}{4\pi r}\left[\mathbf E-(\mathbf E\cdot\hat r)\hat r\right].$$

By axial symmetry only the $z$ component survives, so

$$L_z=\frac{\varepsilon_0\mu_0 q_m}{4\pi}\int_0^\infty r\,dr\oint\left(E_z-E_r\cos\theta\right)d\Omega .$$

The field momentum density is purely azimuthal, so the net momentum in any sphere centred on the monopole is zero. The result for such a region therefore does not depend on the point about which moments are taken.

### Angular integrals

Let $k=1/4\pi\varepsilon_0$.

**Inside, $r<d$.** The average of $\mathbf E$ over the sphere equals the external charge's field at the centre, so $\oint E_z\,d\Omega=-4\pi kq/d^2$. Only the $l=1$ multipole contributes to $\oint E_r\cos\theta\,d\Omega$, which equals $-4\pi kq/3d^2$. Hence

$$\oint(E_z-E_r\cos\theta)\,d\Omega=-\frac{8\pi kq}{3d^2}.$$

**Outside, $r>d$.** The average of $\mathbf E$ over a sphere enclosing the charge is zero. The $l=1$ term gives $\oint E_r\cos\theta\,d\Omega=8\pi kqd/3r^3$. Hence

$$\oint(E_z-E_r\cos\theta)\,d\Omega=-\frac{8\pi kqd}{3r^3}.$$

### Radial integrals

$$\int_0^d r\,\frac{8\pi kq}{3d^2}\,dr=\frac{4\pi kq}{3},\qquad \int_d^\infty r\,\frac{8\pi kqd}{3r^3}\,dr=\frac{8\pi kq}{3}.$$

The total magnitude is $4\pi kq$, which gives

$$\mathbf L_{\text{total}}=-\frac{\mu_0 q q_m}{4\pi}\hat z .$$

This is Thomson's result: it is independent of $d$ and, for $qq_m>0$, points from the charge toward the monopole. It serves as a check on the calculation.

The fraction inside the sphere is

$$\frac{L_{\text{inside}}}{L_{\text{total}}}=\frac{4\pi kq/3}{4\pi kq}=\boxed{\dfrac13}$$
