**No.** In general $\mathbf L_{\text{mech}}$ is not conserved and the trajectory is not planar. The only exception (for $qq_m\neq0$) is purely radial motion.

## Setup

The monopole sits at the origin:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\kappa\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad \kappa\equiv\frac{\mu_0 qq_m}{4\pi}.$$

We take non-relativistic motion, $r\neq0$, and neglect radiation reaction.

## 1. $\mathbf L_{\text{mech}}$ is not conserved

Since $\mathbf v\times m\mathbf v=0$,

$$\dot{\mathbf L}_{\text{mech}}=\mathbf r\times m\dot{\mathbf v}=\frac{\kappa}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\frac{\kappa}{r^3}\left[r^2\mathbf v-(\mathbf r\cdot\mathbf v)\,\mathbf r\right].$$

Using $\mathbf r\cdot\mathbf v=r\dot r$,

$$\dot{\mathbf L}_{\text{mech}}=\kappa\left(\frac{\mathbf v}{r}-\frac{\dot r\,\mathbf r}{r^2}\right)=\kappa\,\frac{d\hat{\mathbf r}}{dt}.$$

This is nonzero whenever $\mathbf v$ is not parallel to $\mathbf r$. $\qquad\blacksquare$

## 2. What is conserved

$$\boxed{\mathbf J=m\,\mathbf r\times\mathbf v-\kappa\,\hat{\mathbf r}=\text{constant}}$$

The term $-\kappa\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field. Because $\mathbf L_{\text{mech}}\perp\hat{\mathbf r}$:

- $\mathbf J\cdot\hat{\mathbf r}=-\kappa$, so $\cos\theta=-\kappa/|\mathbf J|$ is constant, where $\theta$ is the angle between $\mathbf r$ and $\mathbf J$. **The particle moves on a cone** with its apex at the monopole.
- $|\mathbf J|^2=|\mathbf L_{\text{mech}}|^2+\kappa^2$, so $|\mathbf L_{\text{mech}}|$ is constant. Only its **direction** changes.

## 3. The trajectory is not planar

Non-conservation of $\mathbf L_{\text{mech}}$ does not by itself cover every plane (a plane need not contain the origin), so we prove this directly.

Let $\mathbf L_{\text{mech}}\neq0$ and $\kappa\neq0$. Then $\mathbf v\times\mathbf r\neq0$, so $\mathbf a=\dot{\mathbf v}\neq0$. Also $\mathbf a\perp\mathbf v$ and $\mathbf a\perp\mathbf r$.

Suppose that during some time interval the motion lies in a plane $\hat{\mathbf n}\cdot\mathbf r=d$. Then $\mathbf v$ and $\mathbf a$ are both parallel to that plane.

**Case $d=0$ (plane through the monopole).** Here $\mathbf r$ and $\mathbf v$ lie in the plane, so $\mathbf a\propto\mathbf v\times\mathbf r$ is parallel to $\hat{\mathbf n}$. But $\mathbf a$ must be parallel to the plane and is nonzero. Contradiction.

**Case $d\neq0$.** Write $\mathbf r=d\,\hat{\mathbf n}+\boldsymbol\rho$, with $\boldsymbol\rho\perp\hat{\mathbf n}$ and $\mathbf v=\dot{\boldsymbol\rho}$. The condition $\hat{\mathbf n}\cdot\mathbf a=0$ gives

$$0=\hat{\mathbf n}\cdot(\mathbf v\times\mathbf r)=\hat{\mathbf n}\cdot(\mathbf v\times\boldsymbol\rho),$$

so $\mathbf v\parallel\boldsymbol\rho$. The speed is constant (the magnetic force does no work) and nonzero, so $\boldsymbol\rho$ can vanish only at isolated instants. Away from them, $\mathbf v\parallel\boldsymbol\rho$ means that the direction of $\boldsymbol\rho$ is fixed, so the motion is along a straight line. Then $\mathbf a\parallel\mathbf v$. Together with $\mathbf a\perp\mathbf v$, this gives $\mathbf a=0$. Contradiction.

Therefore **no finite segment of the trajectory lies in any plane**. $\qquad\blacksquare$

## Exceptions

- **Radial motion** ($\mathbf v\parallel\mathbf r$): the force vanishes, $\mathbf L_{\text{mech}}=0$ is conserved, and the path is a straight line (trivially planar).
- **$qq_m=0$:** there is no force, so the particle moves in a straight line.
