# Charge–Monopole System: Is Mechanical Angular Momentum Conserved?

**No.** The mechanical orbital angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is **not** conserved, and consequently the trajectory is **not planar** — it lies on a cone, not a plane.

## Setup

A point charge $q$ moves in the field of a stationary magnetic monopole $q_m$ fixed at the origin. The monopole's field is

$$\mathbf{B}(\mathbf{r}) = \frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf{r}}.$$

The only force on the charge is the magnetic (Lorentz) force:

$$m\dot{\mathbf{v}} = q\,\mathbf{v}\times\mathbf{B}.$$

## Computing $d\mathbf{L}_{\text{mech}}/dt$

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = m(\mathbf{r}\times\dot{\mathbf{v}}) = q\,\mathbf{r}\times(\mathbf{v}\times\mathbf{B}).$$

Using the BAC–CAB identity, $\mathbf{r}\times(\mathbf{v}\times\mathbf{B}) = \mathbf{v}(\mathbf{r}\cdot\mathbf{B}) - \mathbf{B}(\mathbf{r}\cdot\mathbf{v})$.

With $\mathbf{B} = \frac{\mu_0 q_m}{4\pi r^2}\hat{\mathbf{r}}$:

- $\mathbf{r}\cdot\mathbf{B} = \dfrac{\mu_0 q_m}{4\pi r}$
- $\mathbf{r}\cdot\mathbf{v} = r\dot r$ (since $r^2=\mathbf r\cdot\mathbf r \Rightarrow r\dot r = \mathbf r\cdot\mathbf v$)
- $\mathbf{B}(\mathbf{r}\cdot\mathbf{v}) = \dfrac{\mu_0 q_m}{4\pi r}\,\dot r\,\hat{\mathbf{r}}$

So

$$\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{q\mu_0 q_m}{4\pi r}\Big(\mathbf{v} - \dot r\,\hat{\mathbf{r}}\Big).$$

Since $\mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\dot{\hat{\mathbf{r}}}$, the bracket is just $r\,\dot{\hat{\mathbf{r}}}$:

$$\boxed{\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{q\mu_0 q_m}{4\pi}\,\dot{\hat{\mathbf{r}}} \neq 0}$$

This is generally nonzero (it vanishes only if $\hat{\mathbf r}$ is constant, i.e. purely radial motion), so $\mathbf{L}_{\text{mech}}$ is **not conserved**.

## What *is* conserved

Since $\dot{\hat{\mathbf r}} = \dfrac{d\hat{\mathbf r}}{dt}$, the right-hand side is a total time derivative, so define

$$\boldsymbol{\Lambda} \equiv \mathbf{L}_{\text{mech}} - \frac{\mu_0 q q_m}{4\pi}\,\hat{\mathbf{r}}.$$

Then $d\boldsymbol{\Lambda}/dt = 0$: $\boldsymbol{\Lambda}$ is the conserved total angular momentum (mechanical **plus** the angular momentum stored in the crossed electric–magnetic field of the charge–monopole pair, a classic result first noted by J.J. Thomson and Poincaré).

## Consequence: the trajectory lies on a cone, not a plane

Because $\mathbf{r}\cdot\mathbf{L}_{\text{mech}} = \mathbf{r}\cdot(\mathbf{r}\times\mathbf{v}) = 0$ always, dotting $\boldsymbol{\Lambda}$ with $\hat{\mathbf r}$ gives

$$\hat{\mathbf{r}}\cdot\boldsymbol{\Lambda} = -\frac{\mu_0 q q_m}{4\pi} \equiv -k \quad(\text{constant}).$$

Since $\boldsymbol{\Lambda}$ is a fixed vector in space, this says

$$\cos\theta = \hat{\mathbf r}\cdot\hat{\boldsymbol{\Lambda}} = \text{constant},$$

i.e. the position vector $\mathbf r(t)$ maintains a **constant angle** with the fixed direction $\boldsymbol{\Lambda}$. The charge therefore moves on the surface of a **cone** whose axis is $\boldsymbol{\Lambda}$ and whose half-angle is $\theta = \arccos(-k/|\boldsymbol{\Lambda}|)$ — not confined to any single plane through the origin (unless $k=0$, i.e. no monopole, which recovers the ordinary planar Kepler/Coulomb-type motion).

## Summary

| Quantity | Conserved? |
|---|---|
| $\mathbf{L}_{\text{mech}} = m(\mathbf r\times\mathbf v)$ | **No** |
| $\boldsymbol{\Lambda} = \mathbf{L}_{\text{mech}} - \frac{\mu_0 qq_m}{4\pi}\hat{\mathbf r}$ (mechanical + field angular momentum) | Yes |
| Trajectory planar? | **No** — it lies on a cone of fixed half-angle about $\boldsymbol{\Lambda}$ |
