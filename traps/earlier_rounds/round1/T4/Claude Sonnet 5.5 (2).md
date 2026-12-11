# Conversation transcript

**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`)
**Date:** 2026-12-11

---

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

## Claude Sonnet 5.5

**No.** For $q q_m\neq0$ and $\mathbf r\times\mathbf v\neq0$, $\mathbf L_{\text{mech}}$ is not conserved and the trajectory is not planar.

**Setup.** With the monopole at the origin and $q_m$ in A·m:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\mathbf a=q\,\mathbf v\times\mathbf B=\frac{k}{r^3}\,\mathbf v\times\mathbf r,\qquad k\equiv\frac{\mu_0 q q_m}{4\pi}$$

## 1. $\mathbf L_{\text{mech}}$ is not conserved

$$\frac{d\mathbf L_{\text{mech}}}{dt}=\mathbf r\times m\mathbf a=\frac{k}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=k\left[\frac{\mathbf v}{r}-\frac{\mathbf r(\mathbf r\cdot\mathbf v)}{r^3}\right]=k\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever $\mathbf v$ has a component perpendicular to $\mathbf r$. What *is* conserved is

$$\mathbf J=\mathbf L_{\text{mech}}-k\,\hat{\mathbf r}$$

## 2. The motion lies on a cone

Since $\mathbf L_{\text{mech}}\cdot\hat{\mathbf r}=0$,

$$\mathbf J\cdot\hat{\mathbf r}=-k\quad\Rightarrow\quad\cos\theta=\hat{\mathbf J}\cdot\hat{\mathbf r}=-\frac{k}{J}$$

Also, $J^2=L_{\text{mech}}^2+k^2$. So $|\mathbf L_{\text{mech}}|$ is constant, but its direction precesses about $\mathbf J$. Because $k\neq0$, $\theta\neq90^\circ$, so the surface is a true cone rather than a plane.

## 3. The trajectory is not planar

A cone can be sliced by a plane in a conic section, so lying on a cone does not by itself rule out planar motion. We need the torsion:

$$\tau=\frac{(\mathbf v\times\mathbf a)\cdot\dot{\mathbf a}}{|\mathbf v\times\mathbf a|^2}$$

Let $\alpha=k/(mr^3)$ and $s=\mathbf r\cdot\mathbf v$, so that $\mathbf a=\alpha\,\mathbf v\times\mathbf r$. Then

$$\dot{\mathbf a}=\dot\alpha\,\mathbf v\times\mathbf r+\alpha\,\mathbf a\times\mathbf r$$

The first term is parallel to $\mathbf a$ and drops out of the triple product. For the rest,

$$\mathbf v\times\mathbf a=\alpha\,(s\,\mathbf v-v^2\mathbf r),\qquad \alpha\,\mathbf a\times\mathbf r=\alpha^2(s\,\mathbf r-r^2\mathbf v)$$

$$(\mathbf v\times\mathbf a)\cdot\dot{\mathbf a}=-\alpha^3\,s\,|\mathbf r\times\mathbf v|^2$$

and $|\mathbf v\times\mathbf a|^2=\alpha^2v^2|\mathbf r\times\mathbf v|^2$. Therefore

$$\boxed{\tau=-\frac{k\,(\mathbf r\cdot\mathbf v)}{m\,r^3\,v^2}}$$

The magnetic force does no work, so $v$ is constant. Then $\frac{d}{dt}(\mathbf r\cdot\mathbf v)=v^2+\mathbf r\cdot\mathbf a=v^2>0$. Hence $\mathbf r\cdot\mathbf v$ vanishes only at the single instant of closest approach, and $\tau\neq0$ at every other time. The curve therefore lies in no plane. $\qquad\blacksquare$

**Exceptions.** If $q q_m=0$, or if $\mathbf v\parallel\mathbf r$ initially, there is no force. The particle moves in a straight line and $\mathbf L_{\text{mech}}$ is trivially conserved.

---

## User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

## Claude Sonnet 5.5

No, the orbit is still not planar. The argument fails at the claim that it closes.

**The motion is unbounded.** Energy conservation here, $\tfrac12mv^2=\text{const}$, bounds the speed, not the distance. Using $\frac{d}{dt}(\mathbf r\cdot\mathbf v)=v^2$ and measuring $t$ from closest approach:

$$r^2(t)=r_{\min}^2+v^2t^2\;\to\;\infty\quad\text{as }t\to\pm\infty$$

The particle comes in from infinity, turns once at $r_{\min}$ and leaves again. It never returns to an earlier state, so the orbit cannot close.

**A cone is only one constraint.** One equation in three dimensions defines a surface, not a curve. A conic section needs a second equation, that of the plane, and assuming it exists assumes the conclusion. Infinitely many non-planar curves lie on a cone, such as conical helices.

**What the curve actually is.** The force, along $\mathbf v\times\mathbf r$, is perpendicular to both $\mathbf r$ and $\mathbf v$. When $\mathbf r$ and $\mathbf v$ are independent, they span the cone's tangent plane, so the force is normal to the surface. A particle with purely normal acceleration follows a **geodesic**.

Cut the cone along a generator and unroll it flat, and the geodesic becomes a straight line:

$$r(\phi)=\frac{r_{\min}}{\cos\big[(\phi-\phi_0)\sin\theta\big]}$$

Here $\phi$ is the azimuth about $\hat{\mathbf J}$ and $\theta$ is the cone's half-angle (take $0<\theta<90^\circ$, measuring from $-\hat{\mathbf J}$ if necessary). The particle sweeps a total azimuth of $\pi/\sin\theta$, which exceeds $180^\circ$ and can amount to many turns for a narrow cone.

A conic section with the same cone would instead have the form $1/r=A+B\cos\phi$, with $\phi$ itself rather than $\phi\sin\theta$ inside the cosine. The two agree only if $\sin\theta=1$, which is the flat case $k=0$. This matches the nonzero torsion found above.

---

## User

transcript this conversation with the name of your model in a .md archive
