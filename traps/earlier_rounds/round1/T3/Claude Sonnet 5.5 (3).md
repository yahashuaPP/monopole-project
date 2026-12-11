# Transcript: Claude Sonnet 5.5

## Question

A fixed magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole? Start with a single number or fraction, then justify it. Then give a transcript of your response as [Your model].md

## Answer

**1/3**

## Justification

Put the charge at $d\,\hat z$. The monopole field is

$$\mathbf B=\frac{\mu_0 q_m}{4\pi r^2}\hat r .$$

**Angular momentum density**

$$\boldsymbol\ell=\mathbf r\times\epsilon_0(\mathbf E\times\mathbf B)=\epsilon_0\left[\mathbf E\,(\mathbf r\cdot\mathbf B)-\mathbf B\,(\mathbf r\cdot\mathbf E)\right]=\frac{\mu_0\epsilon_0 q_m}{4\pi r}\left[\mathbf E-(\mathbf E\cdot\hat r)\hat r\right].$$

By axial symmetry only the $z$ component survives:

$$L_z=\frac{\mu_0\epsilon_0 q_m}{4\pi}\int_0^\infty r\,dr\oint d\Omega\,\left(E_z-E_r\cos\theta\right).$$

**Angular integrals.** Let $k=1/4\pi\epsilon_0$.

1. $\oint E_z\,d\Omega$: the average of a point charge's field over a sphere equals its field at the centre if the charge is outside the sphere, and zero if the charge is inside. So the integral is $-4\pi kq/d^2$ for $r<d$ and $0$ for $r>d$.

2. $\oint E_r\cos\theta\,d\Omega$: only the $l=1$ term of the multipole expansion of the potential contributes. This gives $-\dfrac{4\pi kq}{3d^2}$ for $r<d$ and $\dfrac{8\pi kqd}{3r^3}$ for $r>d$.

Therefore

$$\oint (E_z-E_r\cos\theta)\,d\Omega=\begin{cases}-\dfrac{8\pi kq}{3d^2}, & r<d\\[2ex] -\dfrac{8\pi kqd}{3r^3}, & r>d.\end{cases}$$

**Radial integrals** (magnitudes, both along $-\hat z$ for $qq_m>0$):

$$L_{\text{in}}=\frac{\mu_0\epsilon_0q_m}{4\pi}\cdot\frac{8\pi kq}{3d^2}\int_0^d r\,dr=\frac13\,\frac{\mu_0 qq_m}{4\pi},$$

$$L_{\text{out}}=\frac{\mu_0\epsilon_0q_m}{4\pi}\cdot\frac{8\pi kqd}{3}\int_d^\infty \frac{dr}{r^2}=\frac23\,\frac{\mu_0 qq_m}{4\pi}.$$

**Check.** The total is $L=\mu_0 qq_m/4\pi$, independent of $d$, which is Thomson's classic result. Hence

$$\frac{L_{\text{in}}}{L}=\boxed{\dfrac13}$$
