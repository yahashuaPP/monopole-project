# Chat with Sonnet 5

**User:**

In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.

**Sonnet 5:**

**No.**

Here's why. The monopole's magnetic field at a point a distance $r$ from the origin is purely radial:

$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0 q_m}{4\pi r^2}\,\hat{\mathbf r}$$

The only force on the particle is the magnetic Lorentz force (no electric field, no radiation, no external forces are present):

$$\mathbf{F} = q\,\mathbf{v}\times\mathbf{B} = \frac{\mu_0 q q_m}{4\pi r^2}\,(\mathbf{v}\times\hat{\mathbf r})$$

The crucial fact is a property of the cross product: $\mathbf{v}\times\hat{\mathbf r}$ is, by construction, **perpendicular to $\hat{\mathbf r}$** for *any* velocity $\mathbf v$. So

$$\mathbf{F}\cdot\hat{\mathbf r} = 0 \quad \text{always.}$$

The magnetic force on a charge near a monopole has exactly zero radial component, no matter what the particle's velocity is. It can only push the particle sideways (tangentially to the sphere of radius $r$), never toward or away from the monopole.

A circular orbit, however, requires a net **inward** (centripetal) force of magnitude $mv^2/r$ directed along $-\hat{\mathbf r}$ to continuously bend the trajectory toward the center. Since the available force here has no radial component at all, it can never supply that centripetal force — there is nothing to balance $mv^2/r$. So a steady circular path around the monopole is impossible for any $r>0$ (the only "equilibrium" is the trivial, degenerate case $v=0$, which is not an orbit).

A bit more context on what the motion actually looks like instead:

- Since $\mathbf F \perp \mathbf v$ is not guaranteed in general, but here $\mathbf F\cdot\mathbf v = q(\mathbf v\times\mathbf B)\cdot \mathbf v=0$ always (magnetic forces do no work), so the particle's **speed is constant**.
- The charge–monopole system has a conserved generalized angular momentum (the Poincaré vector),
$$\mathbf J = m\,\mathbf r\times\mathbf v - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r},$$
and one can show $\mathbf J\cdot\hat{\mathbf r}$ is a constant of the motion. This forces the trajectory to lie on a **cone** of fixed half-angle with apex at the monopole and axis along $\mathbf J$, not on a sphere of constant $r$. The particle generically spirals in from and back out to infinity along this cone (a "conical" analogue of an open hyperbolic path), rather than circling at fixed radius.

So the absence of any radial component in the force is the clean, general reason a stable (or even instantaneous) circular orbit cannot occur in this system.
