# Transcript — Claude Sonnet 5

**User prompt:**

A fixed magnetic monopole $q_m$ (in A·m) sits at the origin and a static point charge $q$ sits at distance $d$ from it, in SI units. What fraction of the total angular momentum stored in their electromagnetic field lies inside the sphere of radius $d$ centred on the monopole?

---

## Answer: 1/3

Exactly one-third of the total electromagnetic angular momentum sits inside the sphere of radius $d$ centered on the monopole — independent of the values of $q$, $q_m$, or $d$ itself.

### Setup

Place the monopole $q_m$ at the origin and the charge $q$ on the $z$-axis at $z=d$. In spherical coordinates $(r,\theta,\phi)$ centered on the monopole:

$$\mathbf{B} = \frac{\mu_0 q_m}{4\pi r^2}\hat{\mathbf r}, \qquad \mathbf{E} = \frac{q}{4\pi\epsilon_0 s^3}(r\hat{\mathbf r} - d\hat{\mathbf z}), \quad s^2 = r^2+d^2-2rd\cos\theta$$

The field momentum density $\mathbf g=\epsilon_0\mathbf E\times\mathbf B$ gives an angular-momentum density $\boldsymbol\ell = \mathbf r\times\mathbf g$ whose $z$-component, after using $\hat{\mathbf z}\times\hat{\mathbf r}=\sin\theta\,\hat{\boldsymbol\phi}$ and $\hat{\boldsymbol\theta}\cdot\hat{\mathbf z}=-\sin\theta$, reduces to

$$\ell_z = -\frac{\mu_0 q q_m d}{16\pi^2}\,\frac{\sin^2\theta}{r\,s^3}$$

### Angular integral

Doing the $\phi$ and $\theta$ integrals (substituting $u=\cos\theta$, then $t = r^2+d^2-2rdu$, using $a-b=(r-d)^2$, $a+b=(r+d)^2$) gives a function

$$I(r)=\int_{-1}^1 (1-u^2)s^{-3}\,du$$

that evaluates in closed form to

$$I(r) = \begin{cases} \dfrac{4}{3d^3}, & r<d \\[2mm] \dfrac{4}{3r^3}, & r>d \end{cases}$$

This is continuous at $r=d$, where both branches give $4/(3d^3)$. (Check: at $r=0$, $s=d$ identically, and direct evaluation of $\int_{-1}^1(1-u^2)/d^3\,du = 4/(3d^3)$ matches the $r<d$ branch.)

### Radial integral

$$L_z = -\frac{\mu_0 q q_m d}{8\pi}\int_0^\infty r\,I(r)\,dr$$

Splitting the integral:

- **Inside** ($0<r<d$): $\displaystyle\int_0^d \frac{4r}{3d^3}\,dr = \frac{2}{3d}$
- **Outside** ($r>d$): $\displaystyle\int_d^\infty \frac{4}{3r^2}\,dr = \frac{4}{3d}$

Total: $\dfrac{2}{3d}+\dfrac{4}{3d} = \dfrac{2}{d}$, giving

$$L_z^{\text{total}} = -\frac{\mu_0 q q_m}{4\pi}$$

— the well-known Thomson result: the field angular momentum is independent of the separation $d$. This matches the standard textbook result and confirms the setup/normalization is correct.

### The fraction asked for

$$\text{fraction inside } r<d \;=\; \frac{2/(3d)}{2/d} \;=\; \boxed{\frac{1}{3}}$$

The remaining two-thirds of the total angular momentum lies in the region $r>d$ (outside the sphere, which has the point charge sitting exactly on its surface).
