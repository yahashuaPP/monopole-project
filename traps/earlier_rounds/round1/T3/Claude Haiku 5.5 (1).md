# Fraction of field angular momentum inside the sphere of radius d

**Answer: 1/3.** One third of the field angular momentum lies inside the sphere of radius $d$ centred on the monopole, and two thirds lie outside. The result does not depend on $d$, $q$ or $q_m$.

## Justification

**Setup (SI).** Put the monopole at the origin and the charge at $\mathbf{a} = d\,\hat z$. Let $\mathbf{R} = \mathbf{r} - \mathbf{a}$.

$$\mathbf{E} = \frac{q}{4\pi\varepsilon_0}\frac{\mathbf{R}}{R^3}, \qquad \mathbf{B} = \frac{\mu_0 q_m}{4\pi}\frac{\mathbf{r}}{r^3}$$

**Angular momentum density.** The field momentum density is $\varepsilon_0\,\mathbf{E}\times\mathbf{B}$, so the angular momentum density is $\mathbf{r}\times(\varepsilon_0\mathbf{E}\times\mathbf{B})$. With $K = \mu_0 q q_m/(16\pi^2)$ and $\hat{\mathbf r} = \mathbf r/r$:

$$\ell = K\,\frac{\mathbf{r}\times(\mathbf{R}\times\hat{\mathbf r})}{R^3 r^2} = K\,\frac{\mathbf{R}\,r - \hat{\mathbf r}\,(\mathbf r\cdot\mathbf R)}{R^3 r^2}$$

**Axial component.** By symmetry only the $\hat z$ component survives. Write $\mu = \cos\theta$, so $R_z = r\mu - d$ and $\mathbf r\cdot\mathbf R = r^2 - rd\mu$. The numerator's $z$-part collapses to $-dr(1-\mu^2)$, giving

$$\ell_z = -K\,\frac{d\,(1-\mu^2)}{r\,R^3}$$

**Integration.** Integrate over $\phi$ (factor $2\pi$) and substitute $r = ds$, with $R^2 = d^2(1+s^2-2s\mu)$:

$$I_z = -2\pi K\int_0^{d/d} s\,J(s)\,ds \quad\text{with}\quad J(s) = \int_{-1}^{1}\frac{1-\mu^2}{(1+s^2-2s\mu)^{3/2}}\,d\mu$$

Evaluating $J$ with the substitution $u = 1+s^2-2s\mu$ gives a closed form in two pieces:

$$J(s) = \begin{cases} \dfrac{4}{3}, & s<1 \\[2mm] \dfrac{4}{3s^3}, & s>1 \end{cases}$$

Check: as $s\to 0$, $J\to\int_{-1}^1(1-\mu^2)\,d\mu = 4/3$, as expected.

**Inside and outside contributions.**

- Inside ($s<1$): $I_{\text{in}} = -2\pi K\cdot\tfrac{4}{3}\cdot\tfrac12 = -\tfrac{4\pi}{3}K$
- Outside ($s>1$): $I_{\text{out}} = -2\pi K\cdot\tfrac{4}{3}\int_1^\infty s^{-2}\,ds = -\tfrac{8\pi}{3}K$

**Consistency check.** The total is $-4\pi K = -\mu_0 q q_m/(4\pi)$. This matches the known field angular momentum of a charge–monopole pair, whose magnitude $\mu_0 q q_m/(4\pi)$ is independent of separation. The direction is along the line joining the two, from the charge toward the monopole for positive $q q_m$.

**Fraction.**

$$\frac{I_{\text{in}}}{I_{\text{total}}} = \frac{(4\pi/3)K}{4\pi K} = \frac{1}{3}$$
