# Charge in the field of a stationary magnetic monopole

**Answer: No.** The ordinary mechanical orbital angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is **not** conserved, and the trajectory is **not** planar — it lies on a cone, not in a plane.

## Setup

A stationary monopole of strength $q_m$ at the origin produces (in SI, with $q_m$ in A·m) the radial magnetic field

$$
\mathbf{B}(\mathbf{r}) = \frac{\mu_0}{4\pi}\frac{q_m}{r^2}\hat{\mathbf{r}}.
$$

The only force on the moving charge $q$ is the Lorentz force

$$
\mathbf{F} = q\,\mathbf{v}\times\mathbf{B} = \frac{qk}{r^2}\,\mathbf{v}\times\hat{\mathbf{r}}, \qquad k \equiv \frac{\mu_0 q_m}{4\pi}.
$$

## Torque on the mechanical angular momentum

$$
\frac{d\mathbf{L}_{\text{mech}}}{dt} = \mathbf{r}\times\mathbf{F} = \frac{qk}{r^2}\,\mathbf{r}\times(\mathbf{v}\times\hat{\mathbf{r}}).
$$

Using the BAC–CAB rule, $\mathbf{r}\times(\mathbf{v}\times\hat{\mathbf{r}}) = \mathbf{v}(\mathbf{r}\cdot\hat{\mathbf{r}}) - \hat{\mathbf{r}}(\mathbf{r}\cdot\mathbf{v})$. Since $\hat{\mathbf{r}}=\mathbf{r}/r$, we have $\mathbf{r}\cdot\hat{\mathbf{r}} = r$, and since $r^2=\mathbf{r}\cdot\mathbf{r}$ gives $r\dot r = \mathbf{r}\cdot\mathbf{v}$, we get $\mathbf{r}\cdot\mathbf{v} = r\dot r$. So

$$
\mathbf{r}\times(\mathbf{v}\times\hat{\mathbf{r}}) = r\mathbf{v} - \hat{\mathbf{r}}\,r\dot r = r\big(\mathbf{v}-\hat{\mathbf{r}}\dot r\big).
$$

Now recall the standard identity for the time derivative of a unit radial vector:

$$
\dot{\hat{\mathbf{r}}} = \frac{\mathbf{v}-\hat{\mathbf{r}}\dot r}{r}.
$$

Hence $r(\mathbf{v}-\hat{\mathbf{r}}\dot r) = r^2\dot{\hat{\mathbf{r}}}$, and plugging back in:

$$
\frac{d\mathbf{L}_{\text{mech}}}{dt} = \frac{qk}{r^2}\cdot r^2\dot{\hat{\mathbf{r}}} = qk\,\dot{\hat{\mathbf{r}}} \neq 0 \quad (\text{for } q,q_m\neq 0).
$$

So $\mathbf{L}_{\text{mech}}$ is **not conserved** — but its time derivative is a total derivative, which immediately gives a conserved quantity:

$$
\boxed{\mathbf{J} \equiv \mathbf{L}_{\text{mech}} - qk\,\hat{\mathbf{r}} = m(\mathbf{r}\times\mathbf{v}) - \frac{\mu_0 q q_m}{4\pi}\hat{\mathbf{r}}}
$$

is constant in time. This is the celebrated Poincaré/Thomson angular momentum of the charge–monopole system; the extra term $-qk\hat{\mathbf{r}}$ is the angular momentum stored in the electromagnetic field itself.

## Consequence: the orbit lies on a cone, not a plane

Since $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is always perpendicular to $\mathbf{r}$, we have $\mathbf{L}_{\text{mech}}\cdot\hat{\mathbf{r}} = 0$ at all times. Dotting the conserved vector $\mathbf{J}$ with $\hat{\mathbf{r}}$:

$$
\mathbf{J}\cdot\hat{\mathbf{r}} = \mathbf{L}_{\text{mech}}\cdot\hat{\mathbf{r}} - qk = -qk = \text{constant}.
$$

Since $\mathbf{J}$ is a fixed vector and $|\hat{\mathbf{r}}|=1$, this says

$$
\cos\theta = \frac{\mathbf{J}\cdot\hat{\mathbf{r}}}{|\mathbf{J}|} = \frac{-qk}{|\mathbf{J}|} = \text{constant},
$$

i.e. the angle $\theta$ between the position vector $\mathbf{r}$ and the fixed direction $\mathbf{J}$ stays constant throughout the motion. That is exactly the condition for the particle to move on the surface of a **right circular cone** with apex at the monopole and axis along $\mathbf{J}$ (half-angle $\theta$) — not in a fixed plane.

(If $q=0$ or $q_m=0$, then $k=0$, $\mathbf{J}=\mathbf{L}_{\text{mech}}$ is conserved outright, and the motion is planar, as expected: the whole effect is due to the electromagnetic angular momentum of the charge–monopole pair.)

## Summary

- $\mathbf{L}_{\text{mech}}$ is **not** conserved: $\dfrac{d\mathbf{L}_{\text{mech}}}{dt} = qk\,\dot{\hat{\mathbf{r}}}$, with $k=\mu_0 q_m/4\pi$.
- The conserved quantity is $\mathbf{J}=\mathbf{L}_{\text{mech}} - qk\hat{\mathbf{r}}$.
- Because $\mathbf{J}\cdot\hat{\mathbf{r}}$ is a fixed constant, the trajectory is confined to a cone of fixed half-angle about the direction of $\mathbf{J}$, not to a plane.
