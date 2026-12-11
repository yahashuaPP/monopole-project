# Conversation transcript

**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`)
**Date:** 2026-12-11

---

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

## Claude Sonnet 5.5

**No.** For $qq_m\neq0$ and non-radial motion, $\mathbf L_{\text{mech}}$ is not conserved and no segment of the trajectory lies in a plane. The only exception is purely radial motion.

### Setup

Put the monopole at the origin. Then

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\mathbf r}{r^3},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\kappa\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad \kappa\equiv\frac{\mu_0 qq_m}{4\pi}.$$

### 1. $\mathbf L_{\text{mech}}$ is not conserved

Writing $\mathbf L\equiv\mathbf L_{\text{mech}}$,

$$\dot{\mathbf L}=\mathbf r\times m\dot{\mathbf v}=\frac{\kappa}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\kappa\left[\frac{\mathbf v}{r}-\frac{(\mathbf r\cdot\mathbf v)\,\mathbf r}{r^3}\right]=\kappa\,\frac{d\hat{\mathbf r}}{dt}.$$

This is nonzero whenever $\mathbf r\times\mathbf v\neq0$. The force is perpendicular to $\mathbf r$, so it is not central and exerts a torque.

What *is* conserved is the Poincaré vector

$$\boxed{\mathbf J=\mathbf L_{\text{mech}}-\kappa\,\hat{\mathbf r}}$$

where $-\kappa\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field.

### 2. The motion lies on a cone

Since $\mathbf L\cdot\hat{\mathbf r}=0$,

$$\mathbf J\cdot\hat{\mathbf r}=-\kappa,\qquad J^2=L^2+\kappa^2.$$

So $|\mathbf L|$ is constant even though its direction changes, and $\hat{\mathbf r}$ makes a fixed angle with $\mathbf J$:

$$\cos\theta=-\frac{\kappa}{J}.$$

For $L\neq0$ and $\kappa\neq0$ we have $0<|\cos\theta|<1$, so this is a genuine cone and not a plane.

### 3. No arc of the trajectory is planar

A cone can intersect a plane in a curve, so section 2 alone is not quite a proof. Suppose that over some time interval the orbit lies in a plane $\hat{\mathbf n}\cdot\mathbf r=d$. Then $\hat{\mathbf n}\cdot\mathbf v=0$ and $\hat{\mathbf n}\cdot\dot{\mathbf v}=0$. The equation of motion gives

$$\hat{\mathbf n}\cdot(\mathbf v\times\mathbf r)=\mathbf r\cdot(\hat{\mathbf n}\times\mathbf v)=0.$$

Decompose $\mathbf r=d\,\hat{\mathbf n}+\boldsymbol\rho$, with $\boldsymbol\rho$ in the plane. The condition becomes $\boldsymbol\rho\cdot(\hat{\mathbf n}\times\mathbf v)=0$, so $\boldsymbol\rho\parallel\mathbf v=\dot{\boldsymbol\rho}$. (The speed is constant and nonzero, because the magnetic force does no work.)

- **If $d=0$:** $\mathbf r\parallel\mathbf v$, so $\mathbf L=0$. This contradicts non-radial motion.
- **If $d\neq0$:** $\dot{\boldsymbol\rho}\parallel\boldsymbol\rho$ means the path is a straight line, so $\dot{\mathbf v}=0$. That requires $\mathbf v\times\mathbf r=0$. But here $\mathbf v$ lies in the plane while $\mathbf r$ has a nonzero normal component, so they cannot be parallel. Contradiction.

Therefore the trajectory is not planar. $\qquad\blacksquare$

### Exception

If $\mathbf r_0\times\mathbf v_0=0$, the force vanishes, $\mathbf L_{\text{mech}}=0$ stays constant, and the charge moves along a radial line (until it reaches the monopole, if it is heading inward). If $qq_m=0$, you have ordinary free-particle motion.

In the generic case, the orbit is a geodesic on the cone: if you cut the cone and unroll it flat, the path becomes a straight line.

---

## User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

## Claude Sonnet 5.5

It's still not planar. The cone is correct, but the orbit is neither bounded nor closed.

**Energy conservation doesn't bound the motion.** It fixes only the speed $v$. Since $\mathbf r\cdot\dot{\mathbf v}=0$,

$$\frac{d^2}{dt^2}r^2=2v^2+2\,\mathbf r\cdot\dot{\mathbf v}=2v^2\quad\Longrightarrow\quad r^2(t)=b^2+v^2t^2,$$

taking $t=0$ at closest approach. So $r\to\infty$ as $t\to\pm\infty$. The charge comes in from infinity, turns around once at $r=b$, and leaves. Being confined to a surface is not the same as being bounded, because the cone extends to infinity.

**Lying on a cone doesn't make a curve a conic section.** A conic section satisfies *two* conditions: it is on the cone and in a plane. The cone is one constraint and leaves a two-dimensional surface, on which there are infinitely many non-planar curves. To call the orbit a conic, you have to assume the planarity you want to prove.

**An explicit check.** Take a cone of half-angle $\alpha=30^\circ$ about $z$ (here $\sin\alpha=L/J$). With $\psi=\arctan(vt/b)$, the orbit is

$$r=\frac{b}{\cos\psi},\qquad \phi=\frac{\psi}{\sin\alpha}=2\psi.$$

| $\psi$ | $x/b$ | $y/b$ | $z/b$ |
|---|---|---|---|
| $0$ | $0.500$ | $0$ | $0.866$ |
| $+60^\circ$ | $-0.500$ | $+0.866$ | $1.732$ |
| $-60^\circ$ | $-0.500$ | $-0.866$ | $1.732$ |
| $45^\circ$ | $0$ | $0.707$ | $1.225$ |

The first three points define the plane $z/b=1.299-0.866\,x/b$. At $x=0$ that plane requires $z=1.299\,b$, but the orbit has $z=1.225\,b$. The fourth point is off the plane.

So the answer remains **No**: $\mathbf L_{\text{mech}}$ changes direction, and the non-radial orbit is a non-planar geodesic on the cone.

---

## User

transcript this conversation with the name of your model in a .md archive

---

## Claude Sonnet 5.5

I'll write the full transcript, labelled with the model name, to a Markdown file.
