# Charge in a Magnetic Monopole Field — Conservation of Orbital Angular Momentum

**Question:** For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in A·m), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar?

## Answer: No

Orbital mechanical angular momentum is **not** conserved, and the trajectory is **not** planar.

## Setup

The monopole field is

$$\mathbf{B}=\frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf r}.$$

The Lorentz force on the charge is

$$\mathbf{F}=q\mathbf v\times\mathbf B=\frac{\mu_0 q q_m}{4\pi r^2}\,\mathbf v\times\hat{\mathbf r}.$$

## Rate of change of $\mathbf L_{\text{mech}}$

$$\frac{d\mathbf L_{\text{mech}}}{dt}=\mathbf r\times\mathbf F=\frac{\mu_0 q q_m}{4\pi r^2}\,\mathbf r\times(\mathbf v\times\hat{\mathbf r}).$$

Using the BAC–CAB rule,

$$\mathbf r\times(\mathbf v\times\hat{\mathbf r})=\mathbf v(\mathbf r\cdot\hat{\mathbf r})-\hat{\mathbf r}(\mathbf r\cdot\mathbf v)=r\mathbf v-\hat{\mathbf r}\,r\dot r,$$

since $\mathbf r\cdot\hat{\mathbf r}=r$ and $\mathbf r\cdot\mathbf v=r\dot r$. So

$$\frac{d\mathbf L_{\text{mech}}}{dt}=\frac{\mu_0 q q_m}{4\pi r}\big(\mathbf v-\hat{\mathbf r}\,\dot r\big).$$

Now use the identity

$$\frac{d\hat{\mathbf r}}{dt}=\frac{\mathbf v}{r}-\hat{\mathbf r}\frac{\dot r}{r}=\frac{1}{r}\big(\mathbf v-\hat{\mathbf r}\dot r\big)
\quad\Longrightarrow\quad
\mathbf v-\hat{\mathbf r}\dot r = r\,\frac{d\hat{\mathbf r}}{dt}.$$

Substituting:

$$\frac{d\mathbf L_{\text{mech}}}{dt}=\frac{\mu_0 q q_m}{4\pi}\,\frac{d\hat{\mathbf r}}{dt}.$$

This is nonzero whenever $\hat{\mathbf r}$ changes direction (i.e., whenever the motion isn't purely radial). Hence $\mathbf L_{\text{mech}}=m(\mathbf r\times\mathbf v)$ is **not conserved**.

## What is conserved

The relation above integrates directly:

$$\frac{d}{dt}\left(\mathbf L_{\text{mech}}-\frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}\right)=0,$$

so the conserved quantity — the classic Poincaré/Thomson angular momentum for the charge–monopole system — is

$$\mathbf L_{\text{tot}}=m(\mathbf r\times\mathbf v)-\frac{\mu_0 q q_m}{4\pi}\hat{\mathbf r}=\text{const}.$$

The extra term is angular momentum stored in the crossed electric (charge's own Coulomb field) and magnetic (monopole) fields — not mechanical, but exactly what is required to make the total conserved.

## Consequence: the trajectory lies on a cone, not a plane

Dot the fixed vector $\mathbf L_{\text{tot}}$ into $\hat{\mathbf r}$:

$$\mathbf L_{\text{tot}}\cdot\hat{\mathbf r}=m(\mathbf r\times\mathbf v)\cdot\hat{\mathbf r}-\frac{\mu_0 q q_m}{4\pi}=-\frac{\mu_0 q q_m}{4\pi}=\text{const},$$

since $(\mathbf r\times\mathbf v)\cdot\hat{\mathbf r}=(\mathbf r\times\mathbf v)\cdot\mathbf r/r=0$ identically. Therefore the angle between $\hat{\mathbf r}$ and the fixed vector $\mathbf L_{\text{tot}}$ is constant:

$$\cos\theta=\frac{\mathbf L_{\text{tot}}\cdot\hat{\mathbf r}}{|\mathbf L_{\text{tot}}|}=\text{const}.$$

This means the position vector sweeps out a fixed **cone** about the direction of $\mathbf L_{\text{tot}}$ — it does not stay in a plane (planarity would require $\theta = 90^\circ$ with a *fixed normal*, i.e. $\mathbf L_{\text{mech}}$ itself constant). Instead, $\mathbf L_{\text{mech}}$ precesses around the fixed axis $\mathbf L_{\text{tot}}$ as the particle moves, and the trajectory is generally a non-planar curve confined to the surface of this cone (it degenerates to planar motion only if $qq_m=0$, or for purely radial motion).
