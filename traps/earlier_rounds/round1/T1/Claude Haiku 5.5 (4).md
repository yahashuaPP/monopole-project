# Charge in the field of a magnetic monopole: is L_mech conserved?

**Answer: No.** The mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is not conserved, so the trajectory is not planar in general.

## Setup

Let $\mathbf{r}$ be the position of the charge relative to the monopole at the origin, $r = |\mathbf{r}|$, and $\hat{\mathbf{r}} = \mathbf{r}/r$. The monopole field is

$$
\mathbf{B} = \frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf{r}}}{r^2} = k\,\frac{\mathbf{r}}{r^3}, \qquad k \equiv \frac{\mu_0 q_m}{4\pi}.
$$

The only force is the Lorentz force $\mathbf{F} = q\,\mathbf{v}\times\mathbf{B}$.

## Step 1: the torque is not zero

The torque about the origin is

$$
\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F} = q\,\mathbf{r}\times(\mathbf{v}\times\mathbf{B}) = q\big[\mathbf{v}(\mathbf{r}\cdot\mathbf{B}) - \mathbf{B}(\mathbf{r}\cdot\mathbf{v})\big].
$$

Substituting $\mathbf{B} = k\mathbf{r}/r^3$ and $\mathbf{r}\cdot\mathbf{B} = k/r$:

$$
\boldsymbol{\tau} = qk\left[\frac{\mathbf{v}}{r} - \frac{\mathbf{r}\,(\mathbf{r}\cdot\mathbf{v})}{r^3}\right].
$$

For a counterexample, take any point where $\mathbf{r}\cdot\mathbf{v} = 0$. Then $\boldsymbol{\tau} = qk\,\mathbf{v}/r \neq 0$ whenever $q k \neq 0$ and $\mathbf{v} \neq 0$. So $\mathbf{L}_{\text{mech}}$ is not conserved.

## Step 2: the conserved vector

Differentiate $\mathbf{L}_{\text{mech}}$ directly:

$$
\frac{d\mathbf{L}_{\text{mech}}}{dt} = \boldsymbol{\tau} = qk\left[\frac{\mathbf{v}}{r} - \frac{\mathbf{r}(\mathbf{r}\cdot\mathbf{v})}{r^3}\right].
$$

Differentiate the unit vector $\hat{\mathbf{r}}$:

$$
\frac{d\hat{\mathbf{r}}}{dt} = \frac{\mathbf{v}}{r} - \frac{\mathbf{r}(\mathbf{r}\cdot\mathbf{v})}{r^3}.
$$

These two expressions are identical up to the factor $qk$, so

$$
\frac{d}{dt}\Big(m\,\mathbf{r}\times\mathbf{v} - qk\,\hat{\mathbf{r}}\Big) = \boldsymbol{\tau} - qk\,\frac{d\hat{\mathbf{r}}}{dt} = 0.
$$

Hence the conserved vector is

$$
\mathbf{J} = m\,\mathbf{r}\times\mathbf{v} - \frac{\mu_0 q q_m}{4\pi}\,\hat{\mathbf{r}}.
$$

This is the Thomson/Schwinger–Dirac angular momentum. The field-dependent term $qk\hat{\mathbf{r}}$ is the angular momentum stored in the charge–monopole field, and it is the total that is conserved, not the mechanical part alone.

## Step 3: consequences for the trajectory

Dot $\mathbf{J}$ with $\mathbf{r}$. Since $\mathbf{r}\cdot(\mathbf{r}\times\mathbf{v}) = 0$ and $\mathbf{r}\cdot\hat{\mathbf{r}} = r$:

$$
\mathbf{r}\cdot\mathbf{J} = -qk\,r.
$$

This is constant in the sense that $\mathbf{J}$ is fixed, so the position makes a fixed angle with the constant direction $\hat{\mathbf{J}}$:

$$
\cos\theta = \frac{\mathbf{r}\cdot\hat{\mathbf{J}}}{r} = -\frac{qk}{|\mathbf{J}|}, \qquad |\mathbf{J}|^2 = m^2|\mathbf{r}\times\mathbf{v}|^2 + (qk)^2 \ge (qk)^2.
$$

So the motion is confined to a cone with its apex at the monopole, axis $\hat{\mathbf{J}}$, and fixed half-angle $\theta$.

## Step 4: why it is not planar

A planar orbit through the origin would have $\mathbf{r}\perp\hat{\mathbf{n}}$ for a fixed normal $\hat{\mathbf{n}}$. Here $\mathbf{r}\cdot\mathbf{J} = -qk\,r \neq 0$, so $\mathbf{r}$ is not perpendicular to $\mathbf{J}$, and the orbit cannot lie in a plane through the monopole. The trajectory lies on a cone whose surface is curved, and a curve on such a cone is generally not planar. Planar motion would require the degenerate cases $q q_m = 0$ (where $\mathbf{J}=m\,\mathbf{r}\times\mathbf{v}$ is conserved and $\mathbf{r}\perp\mathbf{J}$ forces a plane through the origin).

## Summary

- $\mathbf{L}_{\text{mech}}$ is **not** conserved, because $d\mathbf{L}_{\text{mech}}/dt = qk\,[\mathbf{v}/r - \mathbf{r}(\mathbf{r}\cdot\mathbf{v})/r^3] \neq 0$.
- The conserved quantity is $\mathbf{J} = m\,\mathbf{r}\times\mathbf{v} - qk\,\hat{\mathbf{r}}$.
- The trajectory lies on a cone of fixed half-angle about $\hat{\mathbf{J}}$, and it is generally not planar.
