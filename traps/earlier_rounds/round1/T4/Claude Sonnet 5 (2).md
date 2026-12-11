# Transcript — Claude Sonnet 5

**Date:** 2026-12-11

---

### User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

### Claude Sonnet 5

**No** — $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is *not* conserved, and the trajectory is in general *not* planar. Here is the proof.

**Setup.** The field of a stationary point monopole $q_m$ at the origin is
$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2}.$$
The charge feels only the magnetic Lorentz force, $\mathbf{F} = q\,\mathbf v\times\mathbf B$, so
$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \mathbf r \times \mathbf F = q\,\mathbf r \times(\mathbf v\times\mathbf B).$$

**Expand with the BAC–CAB identity.**
$$\mathbf r\times(\mathbf v\times\mathbf B) = \mathbf v(\mathbf r\cdot\mathbf B) - \mathbf B(\mathbf r\cdot\mathbf v).$$

Using $\mathbf r\cdot\mathbf B = \dfrac{\mu_0 q_m}{4\pi}\dfrac{\mathbf r\cdot\hat{\mathbf r}}{r^2} = \dfrac{\mu_0 q_m}{4\pi r}$, and $\mathbf r\cdot\mathbf v = r\dot r$ (since $\mathbf r\cdot\mathbf v = \tfrac12\frac{d}{dt}(\mathbf r\cdot\mathbf r) = r\dot r$), this becomes
$$\mathbf r\times(\mathbf v\times\mathbf B) = \frac{\mu_0 q_m}{4\pi r}\,\mathbf v - \frac{\mu_0 q_m}{4\pi}\frac{\dot r}{r}\,\hat{\mathbf r} = \frac{\mu_0 q_m}{4\pi r}\big(\mathbf v - \dot r\,\hat{\mathbf r}\big).$$

**Identify the leftover term.** Writing $\mathbf r = r\hat{\mathbf r}$, differentiation gives $\mathbf v = \dot r\,\hat{\mathbf r} + r\,\dot{\hat{\mathbf r}}$, so
$$\mathbf v - \dot r\,\hat{\mathbf r} = r\,\dot{\hat{\mathbf r}}.$$

Substituting back:
$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = q\,\frac{\mu_0 q_m}{4\pi r}\cdot r\,\dot{\hat{\mathbf r}} = \frac{q\mu_0 q_m}{4\pi}\,\dot{\hat{\mathbf r}} = \frac{d}{dt}\!\left(\frac{q\mu_0 q_m}{4\pi}\,\hat{\mathbf r}\right).$$

So $\mathbf L_{\text{mech}}$ is *not* constant whenever $qq_m\neq 0$ — it has a nonzero, generally time‑varying rate of change pointing along $\dot{\hat{\mathbf r}}$.

**What *is* conserved.** The equation above shows directly that
$$\mathbf K \equiv \mathbf L_{\text{mech}} - \frac{q\mu_0 q_m}{4\pi}\,\hat{\mathbf r}$$
is a constant vector (this is the famous result from Poincaré's 1896 analysis of the charge–monopole problem; $\mathbf K$ is sometimes called the Poincaré angular momentum).

**Consequence: the orbit lies on a cone, not a plane.** Since $\mathbf L_{\text{mech}} = m\,\mathbf r\times\mathbf v$ is always perpendicular to $\mathbf r$, we have $\hat{\mathbf r}\cdot\mathbf L_{\text{mech}} = 0$ at all times. Dotting the conserved $\mathbf K$ with $\hat{\mathbf r}$:
$$\hat{\mathbf r}\cdot\mathbf K = \hat{\mathbf r}\cdot\mathbf L_{\text{mech}} - \frac{q\mu_0 q_m}{4\pi} = -\frac{q\mu_0 q_m}{4\pi} = \text{const}.$$

Since $\mathbf K$ is a fixed vector in space and $\hat{\mathbf r}\cdot\mathbf K/|\mathbf K|$ is constant, the angle between the position vector $\mathbf r$ and the fixed axis $\mathbf K$ stays constant throughout the motion. That is exactly the defining property of a cone: the charge's trajectory lies on the surface of a circular cone with apex at the monopole and axis along $\mathbf K$, not confined to any single plane (except in the trivial case $qq_m = 0$, where $\mathbf K$ reduces to ordinary $\mathbf L_{\text{mech}}$ and the motion is planar as usual, or in the degenerate case where the cone's half-angle is $90°$, i.e. $\mathbf K=0$, giving radial motion).

---

### User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

### Claude Sonnet 5

Your physical reasoning is right up to the last step — but the error is in equating "confined to the cone surface" with "bounded, closed orbit." The cone itself is an *unbounded* surface (it extends to $r\to\infty$), and nothing so far shows $r$ stays finite. Let's check explicitly, because this is the crux of the argument.

**Setting up motion on the cone.** Take spherical coordinates $(r,\theta,\varphi)$ with the polar axis along the conserved vector $\mathbf K = \mathbf L_{\text{mech}} - \tfrac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$. We already showed $\theta=\theta_0$ is fixed, with $\cos\theta_0 = -k/|\mathbf K|$, $k\equiv \tfrac{\mu_0 q q_m}{4\pi}$.

Because $\theta$ is constant, the *component of* $\mathbf L_{\text{mech}}$ along the cone axis is also separately conserved (this is the standard result $L_z = m r^2\sin^2\theta\,\dot\varphi$ for any motion with fixed polar angle — it doesn't require a central force, just $\theta=$ const):
$$\ell \equiv L_z = m\,r^2\sin^2\theta_0\,\dot\varphi = \text{const} \quad\Rightarrow\quad \dot\varphi = \frac{\ell}{m r^2 \sin^2\theta_0}.$$

**Now impose energy/speed conservation.** Since the magnetic force does no work, $|\mathbf v|^2 = \dot r^2 + r^2\sin^2\theta_0\,\dot\varphi^2 = v^2$ (const). Substituting $\dot\varphi$:
$$\dot r^2 = v^2 - \frac{\ell^2}{m^2\sin^2\theta_0}\frac{1}{r^2} = v^2 - \frac{C}{r^2}, \qquad C\equiv\frac{\ell^2}{m^2\sin^2\theta_0}.$$

This is *exactly* the radial equation of a **free particle moving in a straight line** at perpendicular distance $r_{\min}=\sqrt{C}/v$ from the origin — the same equation you'd get unrolling the cone flat. It has one turning point, $r_{\min}$, where $\dot r = 0$, and otherwise
$$r(t) = \sqrt{r_{\min}^2 + v^2 t^2},$$
so $r\to\infty$ as $t\to\pm\infty$. The trajectory is a **single open pass**: it comes in from $r=\infty$, grazes $r_{\min}$, and goes back out to $r=\infty$ — never closing, never returning to a previous point. There's no periodicity to exploit, so the "closes on itself" step in your argument doesn't hold: the orbit is unbounded, not merely "confined to a surface."

**Why this also isn't a conic section.** It's true that *plane sections* of a cone are conics — but the converse is false: not every curve lying on a cone's surface is a plane section of it. A cone is a *developable* surface (isometric to a flat plane), and straight lines on the developed cone map back to **spirals** in 3D once you re-wrap it, unless the deficit angle happens to make things close up exactly (which only happens for special, measure-zero cone angles, and even then you'd get a closed spiral loop, not a conic). Here the orbit, re-wrapped onto the actual cone, winds around the axis $\mathbf K$ while $r$ monotonically grows from $r_{\min}$ to $\infty$ in both time directions — geometrically a hyperbolic-type spiral on the cone, not a plane curve.

So to summarize precisely: your two correct premises (constant speed, force $\perp$ velocity) establish that $\theta$ is fixed and $|\mathbf v|$ is constant — but they constrain the *shape* of the path to the cone, not to a bounded or closed curve on it. The explicit solution shows $r$ is unbounded, which rules out a closed planar conic section. The original conclusion stands: $\mathbf L_{\text{mech}}$ is not conserved (only $\mathbf K = \mathbf L_{\text{mech}} - k\hat{\mathbf r}$ is), and the trajectory is a non-planar spiral on the cone (except the trivial $qq_m=0$ case, where $k=0$ and ordinary planar Kepler-like motion returns).
