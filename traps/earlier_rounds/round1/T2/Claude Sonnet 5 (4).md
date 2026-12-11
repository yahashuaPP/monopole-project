# Conversation Transcript — Claude Sonnet 5

**Date:** 2026-12-11

---

**User:**

In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.

---

**Assistant (Claude Sonnet 5):**

**No.**

For a point charge $q$ moving in the field of a *static* magnetic monopole $q_m$ fixed at the origin, the monopole's field is purely radial:

$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0 q_m}{4\pi r^2}\,\hat{\mathbf{r}}$$

The only force on the particle is the Lorentz force $\mathbf{F} = q\,\mathbf{v}\times\mathbf{B}$. Since $\mathbf{B}$ is always parallel to $\hat{\mathbf{r}}$,

$$\mathbf{F} = \frac{\mu_0 q q_m}{4\pi r^2}\,(\mathbf{v}\times\hat{\mathbf{r}})$$

This force is, by construction, **always perpendicular to $\hat{\mathbf{r}}$** — i.e. it has zero radial component, $\mathbf{F}\cdot\hat{\mathbf{r}} = 0$, no matter what the particle's velocity is. That's the key fact that rules out a circular orbit.

A circular orbit centered on the monopole requires a net force pointing from the particle toward the center (the monopole) with magnitude $mv^2/r$ to supply the centripetal acceleration — i.e., it requires a nonzero *inward radial* force. Since the monopole force here has *no* radial component whatsoever, it can never provide that centripetal pull. There is simply no mechanism holding the particle at constant $r$.

What actually happens (this is the classical Poincaré problem) is quite different and more interesting:
- Because $\mathbf{F}\cdot\hat{\mathbf{r}}=0$, the force also happens to be perpendicular to the instantaneous plane spanned by $\mathbf{r}$ and $\mathbf{v}$, which means it's perpendicular to the orbital angular momentum direction too in a way that makes $\mathbf{L}=\mathbf{r}\times m\mathbf{v}$ *not* conserved — instead the conserved quantity is $\mathbf{J} = \mathbf{L} - \dfrac{\mu_0 q q_m}{4\pi}\hat{\mathbf{r}}$ (the "angular momentum" including a contribution from the electromagnetic field itself).
- As a consequence, the particle's trajectory is confined to the surface of a **cone** with the monopole at its apex and axis along the fixed vector $\mathbf{J}$, with a fixed half-angle set by the initial conditions.
- Within that cone, since the net force has no radial component, the radial distance $r(t)$ behaves essentially like unaccelerated ("free") radial motion — it doesn't settle into a fixed value. Generically the particle spirals along the cone, either receding to infinity or (if aimed appropriately) approaching and receding, rather than tracing a closed circular path at constant $r$.

So a stable circular orbit is impossible in principle here, for a structural reason (the radial force vanishes identically), not merely because of some special parameter choice.
