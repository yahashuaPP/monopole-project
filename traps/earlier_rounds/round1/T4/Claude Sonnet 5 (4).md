# Transcript — Claude Sonnet 5

**Date:** 2026-12-11

---

### User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

### Claude Sonnet 5

## No.

$\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is **not** conserved, and the trajectory is **not** planar — it lies on the surface of a cone.

### Setup

The monopole's field is
$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2} \equiv \frac{k}{r^2}\hat{\mathbf r}, \qquad k\equiv \frac{\mu_0 q_m}{4\pi}$$

The equation of motion is the Lorentz force with no electric field:
$$m\dot{\mathbf v} = q\,\mathbf v\times\mathbf B = \frac{qk}{r^2}\,\mathbf v\times\hat{\mathbf r}.$$

### Rate of change of $\mathbf L_{\text{mech}}$

$$\frac{d\mathbf L_{\text{mech}}}{dt} = m\,\mathbf r\times\dot{\mathbf v} = \mathbf r\times q\mathbf v\times\mathbf B = q\big[\mathbf v(\mathbf r\cdot\mathbf B) - \mathbf B(\mathbf r\cdot\mathbf v)\big]$$

using the BAC–CAB identity. Now evaluate the two scalars:

- $\mathbf r\cdot\mathbf B = \dfrac{k}{r^2}(\mathbf r\cdot\hat{\mathbf r}) = \dfrac{k}{r}$
- $\mathbf r\cdot\mathbf v = r\dot r$ (since $\mathbf r\cdot\mathbf v = \tfrac12\frac{d}{dt}(\mathbf r\cdot\mathbf r) = r\dot r$)

So
$$\frac{d\mathbf L_{\text{mech}}}{dt} = q\left[\frac{k}{r}\mathbf v - \frac{k}{r^2}\hat{\mathbf r}\,r\dot r\right] = qk\left[\frac{\mathbf v}{r} - \frac{\dot r}{r}\hat{\mathbf r}\right].$$

Using $\mathbf v = \dot r\,\hat{\mathbf r} + r\dot{\hat{\mathbf r}}$, the bracket becomes
$$\frac{\mathbf v}{r} - \frac{\dot r}{r}\hat{\mathbf r} = \frac{1}{r}\big(\dot r\hat{\mathbf r} + r\dot{\hat{\mathbf r}}\big) - \frac{\dot r}{r}\hat{\mathbf r} = \dot{\hat{\mathbf r}}.$$

Therefore
$$\frac{d\mathbf L_{\text{mech}}}{dt} = qk\,\dot{\hat{\mathbf r}} = \frac{\mu_0 q q_m}{4\pi}\,\dot{\hat{\mathbf r}} \neq 0$$

in general, since $\hat{\mathbf r}$ keeps rotating as the particle moves. So mechanical orbital angular momentum alone is **not** conserved, and consequently $\mathbf r\times\mathbf v$ changes direction with time, so the motion does **not** stay confined to a fixed plane through the origin.

### What *is* conserved

Since $\dfrac{d\mathbf L_{\text{mech}}}{dt} = qk\,\dot{\hat{\mathbf r}}$, the combination
$$\mathbf J \equiv \mathbf L_{\text{mech}} - qk\,\hat{\mathbf r} = m(\mathbf r\times\mathbf v) - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$$

satisfies $d\mathbf J/dt = 0$: it **is** conserved (Poincaré, 1896) — angular momentum stored in the electromagnetic field itself, $-\frac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$, added to the mechanical part gives a conserved total.

### Geometric consequence: motion on a cone

Since $\mathbf J$ is fixed, and $\mathbf L_{\text{mech}}\cdot\hat{\mathbf r} = 0$ identically, dotting the conserved $\mathbf J$ with $\hat{\mathbf r}$ gives
$$\mathbf J\cdot\hat{\mathbf r} = -qk = -\frac{\mu_0 qq_m}{4\pi} = \text{constant}.$$

So the angle between the fixed direction $\mathbf J$ and the instantaneous radius vector $\hat{\mathbf r}$ is constant:
$$\cos\theta = \frac{\mathbf J\cdot\hat{\mathbf r}}{|\mathbf J|} = -\frac{qk}{|\mathbf J|} = \text{const}.$$

The trajectory lies on a **cone** of fixed half-angle $\theta$ about the axis $\mathbf J$ (degenerating to a plane only in the trivial case $qk=0$). This is the classic signature of monopole–charge scattering: trajectories wrap on a cone rather than staying confined to a plane.

---

### User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

### Claude Sonnet 5

The orbit does lie on a cone — that part stands. But the inference from "confined to a cone" to "therefore planar" doesn't follow, for three separate reasons, and I can show you exactly what the curve actually is.

**1. The orbit is not closed — it's a scattering trajectory.**

A cone is two-dimensional (coordinates $r,\phi$ with $\theta=\theta_0$ fixed). Confinement to it removes only *one* of the particle's three degrees of freedom; nothing forces the remaining $(r,\phi)$ motion to retrace itself. Working out the Lorentz force in spherical coordinates with $\hat{\mathbf z}\parallel\mathbf J$ shows $\mathbf F = q\mathbf v\times\mathbf B$ has **zero radial and zero azimuthal component** — it's purely in $\hat{\boldsymbol\theta}$, and it exactly cancels the centrifugal term that would otherwise change $\theta$. That's why $\theta=\theta_0$ is consistent. But the leftover $(r,\phi)$ equations are then force-free in this precise sense:

Define the "unrolled" angle $\psi \equiv \phi\sin\theta_0$. The arc-length element on the cone is
$$ds^2 = dr^2 + r^2\sin^2\theta_0\,d\phi^2 = dr^2 + r^2 d\psi^2,$$
which is just the flat Euclidean metric in polar coordinates $(r,\psi)$ — a cone has zero Gaussian curvature, so this is exact. Working out $a_r$ in these coordinates from the actual equations of motion gives
$$a_r = \ddot r - r\dot\psi^2 = 0,$$
with $r^2\dot\psi = \text{const}$ — free-particle (straight-line) motion in the flat $(r,\psi)$ plane. The magnetic force does no work *and* exerts no net push within the unrolled surface; all it does is hold the particle to $\theta=\theta_0$.

So: cut the cone along a generator and roll it flat. The trajectory is a straight line in that flattened picture (generically missing the apex, i.e. a line with nonzero impact parameter). Re-rolling that line back onto the actual cone in 3-D space gives an open, spiraling arc — the particle comes in from $r\to\infty$, winds around the cone, reaches a single minimum radius, and spirals back out to $r\to\infty$. It is the monopole analogue of Rutherford scattering, not a periodic orbit. There's no closed curve to even ask "is it planar" about.

**2. "Closed curve on a cone ⟹ conic section" is itself not a valid inference.**

Even granting a closed curve on a cone, plane sections (ellipses, parabolas, hyperbolas when cut by a plane) are a very special, measure-zero family among *all* closed curves a cone can support. "Cut out by a single smooth constraint" just means "lies on a 2-D surface" — that alone doesn't privilege plane sections; you'd need the dynamics to independently produce the extra condition "all points satisfy $\mathbf n\cdot\mathbf r = d$" for some fixed $\mathbf n,d$. Nothing in the force law supplies that.

**3. What conservation actually gives you.**

- Speed is conserved ($\mathbf F\perp\mathbf v$) — true, but that bounds nothing about shape, only $|\dot{\mathbf r}|$.
- $\mathbf J = \mathbf L_{\text{mech}} - \frac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$ is conserved, which is what pins $\theta$ to the cone in the first place — but $\mathbf L_{\text{mech}}=m\,\mathbf r\times\mathbf v$ itself visibly rotates ($\dot{\mathbf L}_{\text{mech}} = qk\dot{\hat{\mathbf r}}\neq0$ whenever $\hat{\mathbf r}$ moves), so the instantaneous orbital plane is not fixed.

So the corrected picture: the trajectory lies on a cone of half-angle $\theta_0=\arccos\!\big(-\tfrac{\mu_0qq_m}{4\pi|\mathbf J|}\big)$ about the $\mathbf J$ axis, is a geodesic-like straight line when the cone is developed flat, and — except in the degenerate case of purely radial motion through the apex — is a genuinely non-planar spiral in 3-D, not a conic section.
