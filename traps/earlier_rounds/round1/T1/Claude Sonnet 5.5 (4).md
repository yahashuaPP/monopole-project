**No.** $\mathbf{L}_{\text{mech}}$ is not conserved, and the trajectory is not planar in general. The only exception (for $qq_m\neq0$) is purely radial motion, $\mathbf r\times\mathbf v=0$, which is a straight line with $\mathbf L_{\text{mech}}=0$.

## Setup

With the monopole at the origin and $q_m$ in $\text{A}\cdot\text{m}$:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=k\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad k\equiv\frac{\mu_0 qq_m}{4\pi}$$

Below, $\mathbf L\equiv\mathbf L_{\text{mech}}$ and $r>0$.

## 1. $\mathbf L$ is not conserved

$$\frac{d\mathbf L}{dt}=\mathbf r\times m\dot{\mathbf v}=\frac{k}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\frac{k}{r^3}\left[r^2\mathbf v-(\mathbf r\cdot\mathbf v)\,\mathbf r\right]=k\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever $\mathbf r\times\mathbf v\neq0$. The force is not central: it is perpendicular to $\mathbf r$ and exerts a torque.

What is conserved is

$$\mathbf J=\mathbf L-k\,\hat{\mathbf r},$$

where $-k\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field.

## 2. What the conservation law implies

Since $\mathbf L\perp\hat{\mathbf r}$:

- $\mathbf J\cdot\hat{\mathbf r}=-k$
- $J^2=L^2+k^2$

Therefore $L=|\mathbf L|$ is constant (only its direction changes), and

$$\cos\theta=\hat{\mathbf J}\cdot\hat{\mathbf r}=-\frac{k}{\sqrt{L^2+k^2}}$$

is constant. The particle moves on a cone with axis $\mathbf J$ and apex at the monopole. For $L\neq0$ and $k\neq0$ we have $0<|\cos\theta|<1$, so the cone is not a plane.

## 3. The trajectory is not planar

A cone also contains plane curves (conic sections), so section 2 alone is not enough.

Take $L\neq0$. The magnetic force does no work, so $v=|\mathbf v|$ is constant. The acceleration is

$$\mathbf a=\frac{k}{mr^3}\,\mathbf v\times\mathbf r=-\frac{k}{m^2r^3}\,\mathbf L\neq0,\qquad \mathbf a\perp\mathbf v$$

Suppose the orbit lies in a fixed plane with unit normal $\hat{\mathbf n}$ during some time interval. Then $\hat{\mathbf n}$ is perpendicular to both $\mathbf v$ and $\mathbf a$, so we can write

$$\hat{\mathbf n}=\hat{\mathbf v}\times\hat{\mathbf L}$$

(up to a sign), and this vector must be constant. Differentiate it. Because $\dot{\hat{\mathbf v}}=\mathbf a/v$ is parallel to $\mathbf L$, the first term of the product rule vanishes:

$$\dot{\hat{\mathbf n}}=\hat{\mathbf v}\times\dot{\hat{\mathbf L}}=\frac{k}{L}\,\hat{\mathbf v}\times\frac{\mathbf v-\dot r\,\hat{\mathbf r}}{r}=-\frac{k\,\dot r}{Lr}\,\hat{\mathbf v}\times\hat{\mathbf r}$$

Here $\hat{\mathbf v}\times\hat{\mathbf r}\neq0$ because $L\neq0$. So $\dot{\hat{\mathbf n}}=0$ requires $\dot r=0$ throughout the interval.

That is impossible, because $\mathbf r\cdot\mathbf a=0$ gives

$$\frac{d^2(r^2)}{dt^2}=2v^2+2\,\mathbf r\cdot\mathbf a=2v^2>0,$$

so $r^2$ cannot be constant on any interval. This is a contradiction. Hence no segment of the orbit with $L\neq0$ lies in a plane. $\qquad\blacksquare$

## Conclusion

For $qq_m\neq0$ and $\mathbf r\times\mathbf v\neq0$, $\mathbf L_{\text{mech}}$ precesses with constant magnitude, and the trajectory is a non-planar curve on a cone (a geodesic of that cone).
