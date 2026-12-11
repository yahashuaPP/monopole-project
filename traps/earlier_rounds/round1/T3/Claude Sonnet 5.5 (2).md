# Transcript: Claude Sonnet 5.5

## Question

A fixed magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it. Then give a transcript of your response as [Your model].md

## Response

**1/3**

### Setup

Put the charge at $d\,\hat z$. The monopole field and the field angular momentum are

$$\mathbf B=\frac{\mu_0 q_m}{4\pi r^2}\hat r,\qquad \mathbf L=\epsilon_0\int \mathbf r\times(\mathbf E\times\mathbf B)\,dV .$$

By axial symmetry only $L_z$ survives. Since

$$\mathbf r\times(\mathbf E\times\hat r)=r\,\big[\mathbf E-(\mathbf E\cdot\hat r)\hat r\big]=r\,E_\theta\,\hat\theta ,$$

and $E_\theta=-\frac1r\partial_\theta V$, the contribution of a ball of radius $R$ is

$$L_z(R)=\frac{\epsilon_0\mu_0 q_m}{2}\int_0^R dr\int_0^\pi \sin^2\theta\,\partial_\theta V\,d\theta
=-\epsilon_0\mu_0 q_m\int_0^R dr\int_0^\pi V\cos\theta\,\sin\theta\,d\theta .$$

### Only the dipole term contributes

Expand the Coulomb potential in Legendre polynomials:

$$V=\frac{q}{4\pi\epsilon_0}\sum_\ell \frac{r_<^\ell}{r_>^{\ell+1}}P_\ell(\cos\theta),$$

where $r_<$ and $r_>$ are the smaller and larger of $r$ and $d$. The angular integral picks out $\ell=1$ and equals $\tfrac23$ times its radial coefficient. Therefore

$$L_z(R)=-\frac{\mu_0 q q_m}{6\pi}\int_0^R \frac{r_<}{r_>^2}\,dr .$$

### Radial integrals

- Inside ($r<d$): $\displaystyle\int_0^d \frac{r}{d^2}\,dr=\frac12$
- Outside ($r>d$): $\displaystyle\int_d^\infty \frac{d}{r^2}\,dr=1$

So

$$L_{\rm in}=-\frac{\mu_0 qq_m}{12\pi},\qquad L_{\rm total}=-\frac{\mu_0 qq_m}{4\pi},\qquad \frac{L_{\rm in}}{L_{\rm total}}=\frac{1/2}{3/2}=\boxed{\dfrac13}$$

### Checks

- The total has the Thomson value $\mu_0 qq_m/4\pi$, independent of $d$, directed from the charge toward the monopole.
- The linear field momentum inside the sphere is zero, because $\mathbf E\times\mathbf B$ is purely azimuthal and cancels around the axis. The partial angular momentum therefore does not change if the reference point is moved.
