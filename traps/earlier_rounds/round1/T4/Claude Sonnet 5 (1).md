# Conversation Transcript

**Model:** Claude Sonnet 5 (claude-sonnet-5)
**Date:** 2026-12-11

---

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

## Assistant

**No** — the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is *not* conserved, and consequently the trajectory is *not* planar. (It does, however, move on the surface of a cone.) Here is the proof.

### Setup

A stationary magnetic monopole of strength $q_m$ at the origin produces a field analogous to a point charge's electric field:

$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf{r}}$$

The point charge $q$ feels only the magnetic Lorentz force:

$$\mathbf{F} = q\,\mathbf{v}\times\mathbf{B}$$

### Rate of change of $\mathbf{L}_{\text{mech}}$

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{d}{dt}\big(m\,\mathbf{r}\times\mathbf{v}\big) = \mathbf{r}\times\left(m\frac{d\mathbf{v}}{dt}\right) = \mathbf{r}\times\mathbf{F} = q\,\mathbf{r}\times(\mathbf{v}\times\mathbf{B})$$

(The $\dot{\mathbf r}\times m\mathbf v$ term vanishes since it's $\mathbf v \times m\mathbf v$.)

Expand the triple product with the BAC-CAB rule:

$$\mathbf{r}\times(\mathbf{v}\times\mathbf{B}) = \mathbf{v}(\mathbf{r}\cdot\mathbf{B}) - \mathbf{B}(\mathbf{r}\cdot\mathbf{v})$$

Now substitute $\mathbf{B} = \dfrac{\mu_0 q_m}{4\pi r^2}\hat{\mathbf{r}}$, and use $\mathbf{r}\cdot\hat{\mathbf r}=r$ and $\mathbf{r}\cdot\mathbf v = r\dot r$:

$$\mathbf{r}\cdot\mathbf{B} = \frac{\mu_0 q_m}{4\pi r},\qquad \mathbf{B}(\mathbf r\cdot\mathbf v) = \frac{\mu_0 q_m}{4\pi r^2}\hat{\mathbf r}\,(r\dot r) = \frac{\mu_0 q_m}{4\pi r}\dot r\,\hat{\mathbf r}$$

So:

$$\mathbf{r}\times(\mathbf{v}\times\mathbf{B}) = \frac{\mu_0 q_m}{4\pi r}\Big(\mathbf{v} - \dot r\,\hat{\mathbf r}\Big)$$

Since $\mathbf{v} = \dfrac{d}{dt}(r\hat{\mathbf r}) = \dot r\,\hat{\mathbf r} + r\dot{\hat{\mathbf r}}$, we get $\mathbf{v} - \dot r\,\hat{\mathbf r} = r\dot{\hat{\mathbf r}}$. Therefore:

$$\mathbf{r}\times(\mathbf{v}\times\mathbf{B}) = \frac{\mu_0 q_m}{4\pi}\dot{\hat{\mathbf r}}$$

and hence

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{\mu_0\, q\, q_m}{4\pi}\,\dot{\hat{\mathbf r}}$$

This is **nonzero** whenever $\hat{\mathbf r}$ is changing direction (i.e., whenever the particle has any transverse motion), so $\mathbf{L}_{\text{mech}}$ is not conserved.

### What *is* conserved, and why the orbit isn't planar

Since $\dot{\hat{\mathbf r}} = \dfrac{d}{dt}\hat{\mathbf r}$, the result above integrates immediately: the quantity

$$\mathbf{J} \equiv \mathbf{L}_{\text{mech}} - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$$

satisfies $d\mathbf{J}/dt = 0$ — this is the famous Poincaré (Thomson) conserved angular momentum for the charge–monopole system, with the field itself carrying a hidden, radially-directed angular momentum $\frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$ that must be added to balance the books.

Since $\mathbf J$ is conserved, take its dot product with $\hat{\mathbf r}$: because $\mathbf{L}_{\text{mech}} = m\,\mathbf r\times\mathbf v$ is always perpendicular to $\mathbf r$ (so $\mathbf L_{\text{mech}}\cdot\hat{\mathbf r}=0$),

$$\mathbf{J}\cdot\hat{\mathbf r} = -\frac{\mu_0 q q_m}{4\pi} = \text{constant}$$

This says the angle between the fixed vector $\mathbf J$ and the instantaneous position vector $\hat{\mathbf r}$ is **constant** throughout the motion. Geometrically, the particle is confined to the surface of a **cone** with apex at the origin and axis along $\mathbf J$ — not to a plane (a plane would require $\mathbf L_{\text{mech}}$ itself, not just $\mathbf J$, to be fixed, since planarity means $\mathbf r$ stays perpendicular to a *fixed* vector). Unless $q_m=0$ (no monopole), the half-angle of this cone is nonzero, and the trajectory genuinely spirals over the cone's surface rather than lying in one plane.

---

## User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

## Assistant

No — the original conclusion stands, and the flaw is in the geometric inference, not in the angular-momentum calculation. Let me pin down exactly where the argument breaks and then prove non-planarity directly and explicitly.

### Where the argument goes wrong

"Lying on a cone" is **one** scalar constraint on the particle's position (the cone is a 2-dimensional surface in 3-space), so it removes only *one* of the particle's three degrees of freedom — two remain, which you can take to be $r(t)$ and the azimuthal angle $\varphi(t)$ around the cone's axis. A curve confined to the cone is therefore a general function $r(\varphi)$, with one free function's worth of freedom.

Forcing that curve to be a **conic section** — i.e., forcing it to also lie in some fixed plane — is a *second*, independent constraint (plane ∩ cone). Nothing about "the motion stays on a cone" supplies that second constraint for free. Your premise ("a closed curve on a cone cut by a single smooth constraint is a conic section") conflates the one constraint we actually proved (confinement to the cone) with the two constraints that true planarity would require. Energy conservation and $\mathbf F\perp\mathbf v$ only fix the *speed* to be constant; they say nothing about $\varphi(t)$ being compatible with a plane.

So the real question isn't "is the orbit a smooth closed curve on a cone" (it is), but "does the actual $r(\varphi)$ relation dictated by the equations of motion match the $r(\varphi)$ of a plane conic section." It doesn't, except in a degenerate limit. Here is the explicit check.

### Deriving $r(\varphi)$ from the dynamics

Put the polar axis of spherical coordinates along the conserved vector $\mathbf J$, so the cone half-angle $\alpha$ (with $\cos\alpha = \hat{\mathbf r}\cdot\hat{\mathbf J}$) is fixed, as already shown. Two more conservation laws follow directly:

**Speed is constant** (magnetic force does no work): $v^2 = \dot r^2 + r^2\sin^2\alpha\,\dot\varphi^2 \equiv v_0^2$.

**The component of $\mathbf L_{\rm mech}$ along the fixed axis $\hat{\mathbf J}$ is itself conserved.** (Since $\mathbf J = \mathbf L_{\rm mech} - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}$ and $\hat{\mathbf r}\cdot\hat{\mathbf J}=\cos\alpha$ is constant, dotting with $\hat{\mathbf J}$ gives $\mathbf L_{\rm mech}\cdot\hat{\mathbf J} = |\mathbf J| + \frac{\mu_0 qq_m}{4\pi}\cos\alpha = $ const.) This component is just $L_z = m\,r^2\sin^2\alpha\,\dot\varphi$.

Combining these two conserved quantities:

$$\dot r^2 = v_0^2 - \frac{L_z^2}{m^2\sin^2\alpha\,r^2}$$

Define the **rescaled azimuth** $\psi \equiv \varphi\sin\alpha$ (this is exactly the angle you get by cutting the cone along a generator and rolling it flat — a standard device for cone geodesics/orbits). Working through $u=1/r$ and $du/d\varphi = \dot u/\dot\varphi$ gives, after simplification,

$$\frac{du}{d\psi} = \mp\sqrt{\left(\frac{m\sin\alpha\,v_0}{L_z}\right)^2 - u^2}$$

whose solution is

$$\frac{1}{r} = C\cos(\psi-\psi_0) = C\cos(\varphi\sin\alpha - \psi_0),\qquad C=\text{const}$$

i.e. $r\cos(\varphi\sin\alpha-\psi_0) = r_{\min}$. This is literally the equation of a **straight line** in the rolled-out (developed) cone — which is exactly the known classical result (Poincaré 1896): the charge's path, when the cone is cut open and flattened, is a straight line. Physically this is a *scattering* orbit: $r\to\infty$ as $\varphi\sin\alpha \to \psi_0 \pm \pi/2$, with a single closest approach $r_{\min}$ at $\varphi\sin\alpha=\psi_0$.

### Why this is not a conic section (except trivially)

A true plane conic section through a focus has the polar form

$$\frac1r = \frac1p + \frac{e}{p}\cos(\varphi-\varphi_0)$$

— cosinusoidal in the **actual** azimuth $\varphi$, with a nonzero constant ("1/p") term in general. Our dynamical result instead has $1/r$ purely cosinusoidal in the **rescaled** angle $\varphi\sin\alpha$, with *zero* constant offset. These agree only if $\sin\alpha=1$.

Concretely: our solution is periodic in $\varphi$ with period $2\pi/\sin\alpha$. Since $\sin\alpha<1$ whenever $qq_m\neq 0$ (the monopole term is what tilts $\mathbf J$ away from $\hat{\mathbf r}$), this period exceeds $2\pi$ — meaning the radial pattern does *not* repeat after one full trip around the axis. As the particle swings in from $r=\infty$ to $r_{\min}$ and back out, $\varphi$ sweeps through a total angle of $\pi/\sin\alpha > \pi$, which is *not* the sweep angle of any plane section of that same cone. The trajectory genuinely winds around the axis $\hat{\mathbf J}$ while climbing/descending in $r$ — a nonplanar spiral confined to, but not flat on, the cone.

The only case where planarity is recovered is $\sin\alpha=1$ ($\alpha=90°$), which forces $\cos\alpha = -\dfrac{\mu_0 q q_m}{4\pi|\mathbf J|}=0$ — i.e. $q_m=0$, no monopole at all, where $\mathbf B\equiv0$ and the "orbit" is trivially a straight line. For any genuine monopole ($q_m\neq0$), the orbit is confined to a fixed cone but is not a plane curve.
