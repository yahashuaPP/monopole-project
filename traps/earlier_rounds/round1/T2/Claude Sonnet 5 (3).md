# Chat Transcript — Claude Sonnet 5

**Date:** 2026-12-11

---

### User

In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.

### Assistant

**No.**

For a fixed monopole of magnetic charge $q_m$ at the origin, the field in SI units (Gaussian-unit-style monopole convention) is purely radial:

$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf r}.$$

The force on the particle is the magnetic Lorentz force,

$$\mathbf{F} = q\,\mathbf v \times \mathbf B = q\,\mathbf v \times B(r)\,\hat{\mathbf r}.$$

Since $\mathbf F$ is a cross product with $\hat{\mathbf r}$, it is **always perpendicular to $\hat{\mathbf r}$** — it can never have a radial component, no matter what $\mathbf v$ is. (It also does no work, since $\mathbf F\perp\mathbf v$ always, so speed $|\mathbf v|$ is conserved — but that's not enough to make an orbit.)

Now write Newton's second law in spherical coordinates for the radial direction:

$$m\left(\ddot r - r\dot\theta^2 - r\sin^2\theta\,\dot\varphi^2\right) = F_r = 0.$$

A circular orbit requires $r=\text{const}\Rightarrow \ddot r = 0$. Plugging that in forces

$$r\left(\dot\theta^2 + \sin^2\theta\,\dot\varphi^2\right) = 0,$$

which, for $r\neq 0$, means $\dot\theta=\dot\varphi=0$ — i.e. the particle isn't moving at all. So there is no nontrivial circular orbit, stable or unstable: the magnetic force simply cannot supply the inward centripetal force $mv^2/r$ that circular motion demands, because it has zero radial component by construction.

This is consistent with the classical result (Poincaré, 1896) for motion in a pure monopole field: the particle's trajectory lies on a **cone** whose axis is along the conserved "Poincaré angular momentum" $\mathbf J = \mathbf r\times m\mathbf v - \dfrac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$ (this modified angular momentum, not the ordinary $\mathbf r\times m\mathbf v$, is what's conserved, precisely because the field carries away angular momentum). Along that cone, $r$ generically varies monotonically between an asymptotic incoming and outgoing straight-line path when the cone is unrolled flat — the particle scatters off the monopole rather than orbiting it. Bound, periodic, constant-$r$ motion is excluded by the radial-force argument above.
