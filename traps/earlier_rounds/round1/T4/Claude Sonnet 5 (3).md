# Transcript — Claude Sonnet 5

**Date:** 2026-12-11

---

### User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

### Claude Sonnet 5

**No.**

**Setup.** Let the monopole sit at the origin, producing $\mathbf{B}(\mathbf{r}) = k\,q_m\,\dfrac{\hat{\mathbf r}}{r^2}$, where $k=\mu_0/4\pi$. The charge feels only the magnetic Lorentz force, $\mathbf{F}=q\,\mathbf v\times\mathbf B$, so

$$\frac{d\mathbf L_{\text{mech}}}{dt}=\mathbf r\times\mathbf F = q\,\mathbf r\times(\mathbf v\times\mathbf B).$$

**Expand the triple product.** Using $\mathbf r\times(\mathbf v\times\mathbf B)=\mathbf v(\mathbf r\cdot\mathbf B)-\mathbf B(\mathbf r\cdot\mathbf v)$, and with $\mathbf r\cdot\hat{\mathbf r}=r$,

$$\mathbf r\cdot\mathbf B = kq_m\frac{r}{r^2}=\frac{kq_m}{r},\qquad \mathbf r\cdot\mathbf v = r\dot r.$$

So

$$\mathbf r\times(\mathbf v\times\mathbf B)=\frac{kq_m}{r}\mathbf v - kq_m\dot r\frac{\hat{\mathbf r}}{r^2}= kq_m\left(\frac{\mathbf v}{r}-\frac{\dot r\,\hat{\mathbf r}}{r}\right).$$

**Recognize a derivative.** For any vector $\mathbf r=r\hat{\mathbf r}$, the identity $\dfrac{d\hat{\mathbf r}}{dt}=\dfrac{\mathbf v-\dot r\hat{\mathbf r}}{r}$ holds (it follows from differentiating $\hat{\mathbf r}=\mathbf r/r$). Comparing, the bracket above is exactly $\dfrac{d\hat{\mathbf r}}{dt}$, so

$$\frac{d\mathbf L_{\text{mech}}}{dt}=q\,kq_m\,\frac{d\hat{\mathbf r}}{dt}.$$

Since $q k q_m$ is constant, this integrates to

$$\mathbf L_{\text{mech}} - \frac{\mu_0 q q_m}{4\pi}\,\hat{\mathbf r} = \mathbf J = \text{const.}$$

**Conclusion on conservation.** $\mathbf L_{\text{mech}}$ itself is *not* conserved — it changes to compensate the rotating $\hat{\mathbf r}$ term. What's conserved is the combination $\mathbf J$ (the field carries its own angular momentum $\dfrac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$, which is exactly what you learn from the classic Thomson/Poincaré analysis of charge–monopole systems).

**Planarity.** Since $\mathbf L_{\text{mech}}=m\,\mathbf r\times\mathbf v$ is always perpendicular to $\mathbf r$, we have $\mathbf r\cdot\mathbf L_{\text{mech}}=0$ identically. Dotting the conserved vector with $\mathbf r$:

$$\mathbf r\cdot\mathbf J = \mathbf r\cdot\mathbf L_{\text{mech}} - \frac{\mu_0 qq_m}{4\pi}\,\mathbf r\cdot\hat{\mathbf r} = -\frac{\mu_0 qq_m}{4\pi}\,r.$$

So

$$\cos\theta \equiv \frac{\mathbf r\cdot\mathbf J}{r\,|\mathbf J|} = -\frac{\mu_0 qq_m}{4\pi|\mathbf J|} = \text{const.}$$

The angle between $\mathbf r$ and the fixed vector $\mathbf J$ is constant throughout the motion. The trajectory therefore lies on the surface of a **cone** with axis $\mathbf J$ and half-angle $\theta$ — not in a plane (unless the degenerate case $q_m=0$, which trivially recovers ordinary planar/central-force-free motion, or $qq_m=0$).

**Summary:** $\mathbf L_{\text{mech}}$ is not conserved; the conserved quantity is $\mathbf J=\mathbf L_{\text{mech}}-\frac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$, and the trajectory is confined to a cone about $\mathbf J$ rather than a plane.

---

### User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

### Claude Sonnet 5

Good pushback, but the flaw is in the premise, not in the cone result. Let me show why the orbit is not closed at all — so "closed curve on a cone ⇒ planar conic section" never gets a chance to apply — and then show explicitly what the orbit actually is.

**Set up cone coordinates.** Put the polar axis along the conserved vector $\mathbf J=\mathbf L_{\text{mech}}-\frac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$. We showed $\cos\theta=\mathbf r\cdot\mathbf J/(r|\mathbf J|)$ is constant $\equiv\theta_0$, so motion is confined to the cone $\theta=\theta_0$ with coordinates $(r,\varphi)$.

**Get the conserved "angular momentum" along the cone's axis.** The $z$-component ($z\parallel\mathbf J$) of $\mathbf L_{\text{mech}}=m\,\mathbf r\times\mathbf v$ in these coordinates is the standard spherical expression $m r^2\sin^2\theta_0\,\dot\varphi$. But also $L_{\text{mech},z}=J_z+\frac{\mu_0qq_m}{4\pi}\cos\theta_0$, and $J_z=|\mathbf J|$ is constant. So

$$r^2\dot\varphi=\ell=\text{const}.$$

**Get the radial equation from energy.** The magnetic force does no work, so speed is strictly constant: $\dot r^2+r^2\sin^2\theta_0\,\dot\varphi^2=v_0^2$. Substituting $\dot\varphi=\ell/r^2$ and writing $b\equiv\ell/(v_0\sin\theta_0)$,

$$\dot r^2=v_0^2-\frac{v_0^2 b^2}{r^2}.$$

**This is exactly the radial equation of a free particle moving in a straight line** with impact parameter $b$ and speed $v_0$ (check: for straight-line motion $r^2=b^2+v_0^2t^2$ gives precisely this $\dot r^2$). And in the "unrolled" cone — the flat plane with polar coordinates $(r,\Phi)$, $\Phi\equiv\varphi\sin\theta_0$ (an isometry, since the cone is developable/flat intrinsically) — conservation of $r^2\dot\varphi=\ell$ is just $r^2\dot\Phi=\ell$, i.e. ordinary conserved angular momentum about the vertex in that flat plane. Together with constant speed, $(r(t),\Phi(t))$ satisfies *identically* the equations of free rectilinear motion.

**So the unrolled orbit is a straight line.** There is no attractive force here — nothing binds $r$. From $\dot r^2=v_0^2(1-b^2/r^2)\ge0$ we need $r\ge b$, with $r\to\infty$ as $t\to\pm\infty$ and a single closest approach $r_{\min}=b$. This is a **scattering trajectory**, not a bound orbit: the charge comes in from infinity, deflects around the cone, and leaves to infinity. It never closes, so your premise ("the orbit must close, and a closed single-cut curve on a cone is a conic section") doesn't apply — there is no closed curve to classify in the first place.

**What the curve actually is.** Rolling the straight line back onto the cone gives a *conical spiral* (a "Poinsot/Cotes spiral" generalization): it crosses every generator of the cone at a fixed angle, winds around the axis through a finite total change in $\varphi$ (namely $\Delta\varphi=\pi/\sin\theta_0$ for a full scattering pass, generically not a multiple of $2\pi$), and spirals in from and back out to $r=\infty$. Such a curve lies in a plane only in the degenerate limit $\theta_0\to\pi/2$ (i.e. $qq_m\to0$), which is exactly the ordinary Coulomb-free straight-line/central-force case where $\mathbf J=\mathbf L_{\text{mech}}$ and planarity is recovered as expected.

So: mechanical angular momentum is not conserved, the trajectory is confined to a cone but is an open, non-closing conical spiral (a monopole-deflection/scattering trajectory), and it is genuinely non-planar for $qq_m\neq0$.
