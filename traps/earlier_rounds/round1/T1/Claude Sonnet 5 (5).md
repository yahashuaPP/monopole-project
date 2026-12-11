# Charge–Monopole System: Is Mechanical Angular Momentum Conserved?

**Question:** For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$, is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar?

**Answer: No.**

## Setup

Place the monopole at the origin. Its field is
$$\mathbf{B} = \frac{Q}{r^2}\hat{\mathbf r}, \qquad Q \equiv \frac{\mu_0 q_m}{4\pi}.$$

The charge feels only the magnetic (Lorentz) force:
$$m\dot{\mathbf v} = q\,\mathbf v \times \mathbf B.$$

## Torque on the mechanical angular momentum

$$\dot{\mathbf L}_{\text{mech}} = \mathbf r \times (m\dot{\mathbf v}) = q\,\mathbf r \times (\mathbf v \times \mathbf B)
= q\big[\mathbf v(\mathbf r\cdot\mathbf B) - \mathbf B(\mathbf r\cdot \mathbf v)\big].$$

Using $\mathbf B = Q\hat{\mathbf r}/r^2$:

- $\mathbf r \cdot \mathbf B = Q/r$
- $\mathbf r \cdot \mathbf v = r\dot r$ (from $r^2 = \mathbf r\cdot\mathbf r \Rightarrow r\dot r = \mathbf r\cdot\mathbf v$)

So
$$\dot{\mathbf L}_{\text{mech}} = qQ\left[\frac{\mathbf v}{r} - \frac{\dot r}{r}\hat{\mathbf r}\right] = \frac{qQ}{r}\big[\mathbf v - \dot r\,\hat{\mathbf r}\big].$$

Since $\mathbf v = \dot r\,\hat{\mathbf r} + r\,\dot{\hat{\mathbf r}}$, the bracket reduces to $r\,\dot{\hat{\mathbf r}}$:

$$\dot{\mathbf L}_{\text{mech}} = qQ\,\dot{\hat{\mathbf r}}.$$

This is **not zero** in general (only vanishes for purely radial motion, where $\hat{\mathbf r}$ is constant). So $\mathbf{L}_{\text{mech}}$ is **not conserved** — the electromagnetic field carries angular momentum of its own, and it is the total angular momentum that is conserved:

$$\mathbf J \equiv \mathbf L_{\text{mech}} - qQ\,\hat{\mathbf r} = \text{const.}$$

This is the well-known Poincaré/Thomson conserved quantity for the charge–monopole system.

## Is the trajectory planar?

By definition $\mathbf L_{\text{mech}} = m\,\mathbf r \times \mathbf v$ is always perpendicular to $\mathbf r$, so identically

$$\mathbf L_{\text{mech}} \cdot \hat{\mathbf r} = 0.$$

Therefore

$$\mathbf J \cdot \hat{\mathbf r} = -qQ = \text{const}.$$

Since $\mathbf J$ is a fixed vector and $\hat{\mathbf r}$ is a unit vector, this says

$$\cos\theta(t) = \frac{\mathbf J \cdot \hat{\mathbf r}(t)}{|\mathbf J|} = \frac{-qQ}{|\mathbf J|} = \text{const}.$$

i.e. the position vector maintains a **fixed angle** with the constant vector $\mathbf J$ at all times. This means $\mathbf r(t)$ sweeps out the surface of a **cone** with apex at the monopole, axis along $\mathbf J$, and fixed half-angle $\theta$.

A cone is **not a plane** (except in the degenerate case $Q=0$, i.e. no monopole, or purely radial motion). So:

- $\mathbf L_{\text{mech}}$ is **not** conserved.
- The trajectory is **not planar** in general — it is confined to a cone.
