**No.** $\mathbf L_{\text{mech}}$ is not conserved, and the trajectory is generally not planar. It lies on a cone. The only exception (for $q q_m\neq0$) is purely radial motion.

## Setup (non-relativistic)

The monopole sits at the origin:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\kappa\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad \kappa\equiv\frac{\mu_0 q q_m}{4\pi}.$$

## 1. $\mathbf L_{\text{mech}}$ is not conserved

Write $\mathbf L\equiv\mathbf L_{\text{mech}}$. Then

$$\frac{d\mathbf L}{dt}=\mathbf r\times m\dot{\mathbf v}=\frac{\kappa}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\kappa\left(\frac{\mathbf v}{r}-\frac{(\mathbf r\cdot\mathbf v)\,\mathbf r}{r^3}\right)=\kappa\,\frac{d\hat{\mathbf r}}{dt}.$$

Since

$$\frac{d\hat{\mathbf r}}{dt}=\frac{\mathbf L\times\hat{\mathbf r}}{mr^2},\qquad \mathbf L\perp\hat{\mathbf r},$$

we have $d\mathbf L/dt\neq0$ whenever $\kappa\neq0$ and $\mathbf L\neq0$. $\qquad\blacksquare$

The force is not central: it is perpendicular to the plane of $\mathbf r$ and $\mathbf v$, so it exerts a torque.

## 2. What is conserved

From the result above,

$$\mathbf J\equiv\mathbf L-\kappa\,\hat{\mathbf r}=\text{constant}.$$

The term $-\kappa\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field.

Because $d\mathbf L/dt\propto\mathbf L\times\hat{\mathbf r}$ is perpendicular to $\mathbf L$, the **magnitude** $|\mathbf L|$ is constant, but its **direction** changes.

## 3. The motion lies on a cone

Using $\mathbf L\cdot\hat{\mathbf r}=0$,

$$\mathbf J\cdot\hat{\mathbf r}=-\kappa,\qquad |\mathbf J|^2=L^2+\kappa^2,$$

so

$$\cos\theta=\hat{\mathbf J}\cdot\hat{\mathbf r}=\frac{-\kappa}{\sqrt{L^2+\kappa^2}}=\text{constant}.$$

The charge moves on a cone with its apex at the monopole and its axis along $\mathbf J$. For $L\neq0$ and $\kappa\neq0$, $\theta\neq90^\circ$, so the cone is not a flat plane.

## 4. No plane contains the trajectory

A curve on a cone could still be planar (a conic section), so this needs its own proof.

Assume $L\neq0$, $\kappa\neq0$, and that over some time interval $\hat{\mathbf n}\cdot\mathbf r=d$, with $\hat{\mathbf n}$ and $d$ constant. The plane need not pass through the origin.

Differentiating twice gives $\hat{\mathbf n}\cdot\mathbf v=0$ and $\hat{\mathbf n}\cdot\dot{\mathbf v}=0$. The equation of motion can be written

$$\dot{\mathbf v}=-\frac{\kappa}{m^2r^3}\,\mathbf L,$$

so

$$\hat{\mathbf n}\cdot\mathbf L=0.$$

Differentiate once more, using Section 1:

$$0=\hat{\mathbf n}\cdot\frac{d\mathbf L}{dt}=\frac{\kappa}{mr^2}\,\hat{\mathbf n}\cdot(\mathbf L\times\hat{\mathbf r}).$$

So $\hat{\mathbf n}$ is perpendicular to both $\mathbf L$ and $\mathbf L\times\hat{\mathbf r}$. Since $\{\hat{\mathbf r},\ \hat{\mathbf L},\ \hat{\mathbf L}\times\hat{\mathbf r}\}$ is an orthonormal basis, this forces $\hat{\mathbf n}=\pm\hat{\mathbf r}(t)$. But $\hat{\mathbf n}$ is constant, while $d\hat{\mathbf r}/dt\neq0$. This is a contradiction. $\qquad\blacksquare$

## Exceptions

- **Radial motion** ($\mathbf v\parallel\mathbf r$, so $\mathbf L=0$): $\mathbf v\times\mathbf B=0$, the motion is a straight line, and $\mathbf L=0$ is trivially conserved.
- **No coupling** ($\kappa=0$): the particle is free, $\mathbf L$ is conserved, and the motion is a straight line.
