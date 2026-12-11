**No.** $\mathbf{L}_{\text{mech}}$ is not conserved, and the trajectory is in general not planar. The only exception is purely radial motion ($\mathbf r\times\mathbf v=0$), which is a straight line with $\mathbf L_{\text{mech}}=0$.

## Setup

The monopole sits at the origin, with $q\,q_m\neq0$ and $r\neq 0$:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\frac{k}{r^3}\,\mathbf v\times\mathbf r,\qquad k\equiv\frac{\mu_0 q q_m}{4\pi}$$

## 1. $\mathbf L_{\text{mech}}$ is not conserved

Write $\mathbf L\equiv\mathbf L_{\text{mech}}$. Then

$$\frac{d\mathbf L}{dt}=\mathbf r\times m\dot{\mathbf v}=\frac{k}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\frac{k}{r^3}\left[r^2\mathbf v-(\mathbf r\cdot\mathbf v)\,\mathbf r\right]$$

Since $\mathbf r\cdot\mathbf v=r\dot r$,

$$\frac{d\mathbf L}{dt}=k\left(\frac{\mathbf v}{r}-\frac{\dot r\,\mathbf r}{r^2}\right)=k\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever $\mathbf r\times\mathbf v\neq0$. $\qquad\blacksquare$

## 2. What is conserved

It follows at once that the Poincaré vector is constant:

$$\mathbf J=\mathbf L-k\,\hat{\mathbf r}=\text{const}$$

Because $\mathbf L\perp\hat{\mathbf r}$,

$$\mathbf J\cdot\hat{\mathbf r}=-k,\qquad |\mathbf J|^2=|\mathbf L|^2+k^2$$

So $|\mathbf L|$ is constant (only its direction changes), and $\hat{\mathbf r}$ makes a fixed angle with $\mathbf J$:

$$\cos\theta=-\frac{k}{|\mathbf J|}$$

The particle moves on a **cone** with its apex at the monopole. If $\mathbf L\neq0$, then $0<|\cos\theta|<1$, so the cone is neither a line nor a plane.

## 3. The trajectory is not planar

Lying on a cone does not by itself exclude a plane, because planes cut cones in conic sections. So this needs its own proof.

Assume $\mathbf L\neq0$ and suppose that, over some time interval, the orbit lies in a plane $\mathbf n\cdot\mathbf r=c$, with $\mathbf n$ a constant unit vector. Then $\mathbf n\cdot\mathbf v=0$ and $\mathbf n\cdot\dot{\mathbf v}=0$. The equation of motion gives

$$\mathbf n\cdot(\mathbf v\times\mathbf r)=0$$

Since $\mathbf r$ and $\mathbf v$ are linearly independent, this means $\mathbf n=\alpha\mathbf r+\beta\mathbf v$ for some scalar functions $\alpha,\beta$.

- **If $c=0$:** $\mathbf n$ is perpendicular to both $\mathbf r$ and $\mathbf v$, yet lies in their span. Then $\mathbf n=0$, a contradiction.
- **If $c\neq0$:** dotting with $\mathbf n$ gives $1=\alpha c$. Define the in-plane vector $\boldsymbol\rho=\mathbf r-c\,\mathbf n$. Then $\boldsymbol\rho=-c\beta\,\mathbf v$, so $\boldsymbol\rho\parallel\dot{\boldsymbol\rho}$. Since $\mathbf v\neq0$, $\boldsymbol\rho$ is not identically zero, and on any subinterval where $\boldsymbol\rho\neq0$ its direction is fixed. The motion there is along a straight line, so $\dot{\mathbf v}\parallel\mathbf v$. But the magnetic force also requires $\dot{\mathbf v}\perp\mathbf v$. Hence $\dot{\mathbf v}=0$, so $\mathbf v\times\mathbf r=0$, contradicting $\mathbf L\neq0$.

Therefore no finite segment of a non-radial orbit lies in any plane. $\qquad\blacksquare$

## Conclusion

The magnetic force is perpendicular to $\mathbf v$, so speed and kinetic energy are conserved. It is not a central force, however, so it exerts a torque $k\,d\hat{\mathbf r}/dt$ about the monopole. The conserved angular momentum is $\mathbf J=\mathbf L_{\text{mech}}-k\hat{\mathbf r}$, where $-k\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field. A non-radial orbit is a non-planar curve on the Poincaré cone (in fact a geodesic of that cone, since the acceleration is normal to the surface).
