# Transcript — Monopole Angular Momentum Problem

**Model:** Claude Sonnet 5 (Anthropic)
**Date:** 2026-12-11

---

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

## Assistant

**No.**

### Setup

A monopole of strength $q_m$ (A·m) at the origin produces a magnetic field
$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf{r}}.$$

A charge $q$ moving in this field only feels the Lorentz force:
$$\mathbf{F} = q\,\mathbf{v}\times\mathbf{B} = \frac{\mu_0 q q_m}{4\pi r^2}\,\mathbf{v}\times\hat{\mathbf{r}}.$$

### Rate of change of mechanical angular momentum

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \mathbf{r}\times\mathbf{F} = \frac{\mu_0 q q_m}{4\pi r^2}\,\mathbf{r}\times(\mathbf{v}\times\hat{\mathbf{r}}).$$

Using the BAC–CAB rule, $\mathbf{r}\times(\mathbf{v}\times\hat{\mathbf{r}}) = \mathbf{v}(\mathbf{r}\cdot\hat{\mathbf{r}}) - \hat{\mathbf{r}}(\mathbf{r}\cdot\mathbf{v}) = r\mathbf{v} - \hat{\mathbf{r}}\,(r\dot r)$, since $\mathbf{r}\cdot\hat{\mathbf{r}}=r$ and $\mathbf{r}\cdot\mathbf{v}=r\dot r$. So

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{\mu_0 q q_m}{4\pi r}\big(\mathbf{v} - \dot r\,\hat{\mathbf{r}}\big).$$

Writing $\mathbf{r}=r\hat{\mathbf{r}}$, one has $\mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\dot{\hat{\mathbf{r}}}$, so $\mathbf{v}-\dot r\hat{\mathbf{r}} = r\dot{\hat{\mathbf{r}}}$. Substituting:

$$\boxed{\ \frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{\mu_0 q q_m}{4\pi}\,\dot{\hat{\mathbf{r}}}\ }$$

This is **not zero** in general (it vanishes only for purely radial motion, where $\dot{\hat{\mathbf{r}}}=0$). So $\mathbf{L}_{\text{mech}}$ is **not conserved**, and the standard "central force ⟹ planar orbit" argument fails: the torque is nonzero even though the force is central, because $\mathbf{v}\times\hat{\mathbf{r}}$ need not be perpendicular to the instantaneous orbital plane defined by $\mathbf{r}$ and the *initial* velocity.

### What *is* conserved (and why the orbit is conical, not planar)

The right-hand side is a total time derivative:
$$\frac{d}{dt}\left(\mathbf{L}_{\text{mech}} - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf{r}}\right) = 0.$$

So the conserved vector is
$$\mathbf{K} \equiv \mathbf{L}_{\text{mech}} - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf{r}} = \text{const}.$$

(The term $\frac{\mu_0 q q_m}{4\pi}\hat{\mathbf{r}}$ is the angular momentum stored in the electromagnetic field itself — this is the classic Poincaré/J.J. Thomson monopole problem, and $\mathbf{K}$ is the *total* angular momentum.)

Since $\mathbf{L}_{\text{mech}}=m(\mathbf{r}\times\mathbf{v})$ is always perpendicular to $\mathbf{r}$, $\hat{\mathbf{r}}\cdot\mathbf{L}_{\text{mech}}=0$ at every instant. Dotting the conserved $\mathbf{K}$ with $\hat{\mathbf{r}}$:
$$\hat{\mathbf{r}}\cdot\mathbf{K} = -\frac{\mu_0 q q_m}{4\pi} = \text{const}.$$

Since $\mathbf{K}$ is a fixed vector, this says the angle between $\mathbf{r}(t)$ and the fixed direction $\mathbf{K}$ is constant throughout the motion. **The trajectory therefore lies on the surface of a cone** whose axis is $\mathbf{K}$ and whose half-angle $\alpha$ satisfies $\cos\alpha = -\dfrac{\mu_0 q q_m}{4\pi |\mathbf{K}|}$ — not confined to a plane (unless $q_m=0$, recovering the ordinary planar Kepler/Coulomb-type result).

---

## User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

## Assistant

Your intuition about boundedness and the cone is right, but two separate links in the chain are wrong: (1) being confined to a cone does **not** imply the curve lies in a plane, and (2) the orbit need not close at all. Let me show this concretely by solving the motion on the cone explicitly.

### Setting up coordinates on the cone

Use spherical coordinates $(r,\theta,\varphi)$ with the polar axis along the conserved vector $\mathbf{K}$. We already showed $\theta = \alpha = \text{const}$ (that's the cone). Two more facts finish the job:

**Speed is constant.** The magnetic force does no work, $\mathbf{F}\cdot\mathbf{v}=0$, so $|\mathbf{v}|^2 = \dot r^2 + r^2\dot\theta^2 + r^2\sin^2\theta\,\dot\varphi^2 = v_0^2$ for all $t$. With $\dot\theta=0,\ \theta=\alpha$:
$$\dot r^2 + r^2\sin^2\alpha\,\dot\varphi^2 = v_0^2. \tag{1}$$

**Axial angular momentum is conserved.** Because the whole field is spherically symmetric, picking $\hat{\mathbf K}$ as the polar axis gives an azimuthal symmetry, so the standard spherical-coordinates quantity $L_{\hat K} \equiv mr^2\sin^2\theta\,\dot\varphi$ is conserved along the motion:
$$mr^2\sin^2\alpha\,\dot\varphi = \ell = \text{const}. \tag{2}$$

### The motion is a straight line on the unrolled cone

Define the **unrolled azimuth** $\psi \equiv \varphi\sin\alpha$ — this is the standard trick for a cone: cutting it along a generator and flattening it into a plane turns $(r,\varphi)$ with opening angle $\alpha$ into ordinary flat polar coordinates $(r,\psi)$, since the induced metric on the cone is $ds^2 = dr^2 + r^2\sin^2\alpha\,d\varphi^2 = dr^2 + r^2 d\psi^2$ — exactly flat 2D polar metric.

From (2), $mr^2\dot\psi = \ell/\sin\alpha \equiv \ell''=\text{const}$, and substituting into (1):
$$\dot r^2 + r^2\dot\psi^2 = v_0^2,\qquad mr^2\dot\psi = \ell''.$$

These are precisely the equations of a **free particle** (zero radial force) moving in the flat $(r,\psi)$ plane with constant speed $v_0$ and constant angular momentum $\ell''$. So in the unrolled coordinates the trajectory is literally a **straight line** (a geodesic of the cone) — not an ellipse, not any conic section; there is no force left over once you unroll, because the magnetic force exactly supplies the cone's intrinsic curvature and nothing else.

### Why this is not planar

Now re-roll that straight line back onto the actual cone in 3D. A straight line in the unrolled $(r,\psi)$ plane, at generic impact parameter, sweeps through unrolled angle $\Delta\psi = \pi$ while going from $r=\infty$ in to perihelion and back to $r=\infty$ (same as any straight line missing the origin). Converting back, $\Delta\varphi = \Delta\psi/\sin\alpha = \pi/\sin\alpha$.

Since $\sin\alpha$ depends continuously on initial conditions and on the product $qq_m$, $\pi/\sin\alpha$ is in general **not** a rational multiple of $2\pi$. The trajectory therefore does not close after one pass, and successive passes land at different azimuths $\varphi$ — the orbit precesses around the cone, filling it out rather than closing into a single plane curve. This is the magnetic analogue of apsidal precession: it only reduces to the familiar planar conic when $\sin\alpha=1$, i.e. $\alpha=\pi/2$, which (recall $\cos\alpha = -\mu_0 qq_m/(4\pi|\mathbf K|)$) happens only when $q_m=0$.

### Where the "conic section" argument breaks

A cone is a *developable* surface — intrinsically flat, but extrinsically curved in 3-space. "Cut out by one smooth constraint" only forces planarity when the constraint surface is itself flat in the ordinary (extrinsic) sense, like a plane or a sphere intersected with a plane. A geodesic of a cone is the 3D image of a straight line under a map that is a local isometry but **not** an affine embedding, so straightness in the unrolled picture does not survive as straightness or coplanarity in $\mathbb{R}^3$. Concretely: unless $\sin\alpha=1$, the curve winds around the axis $\mathbf K$ infinitely many times as $r\to\infty$ in either direction (for unbound orbits) or traces a precessing rosette (for bound ones), which is manifestly not contained in any single plane.

So: $\mathbf{L}_{\text{mech}}$ is not conserved, the orbit lies on a cone of half-angle $\alpha$ about $\mathbf K$, and — except in the trivial $q_m=0$ limit — it is **not planar**; it is a geodesic (precessing spiral/rosette) of that cone.
