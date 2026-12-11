# Conversation transcript

**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`)
**Date:** 2026-12-11

---

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

---

## Claude Sonnet 5.5

**No.** For $qq_m\neq0$ and non-radial motion, $\mathbf L_{\text{mech}}$ is not conserved and the trajectory is not planar. It lies on a cone.

**Setup**

The monopole sits at the origin, so

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\frac{\kappa}{r^3}\,\mathbf v\times\mathbf r,\qquad \kappa\equiv\frac{\mu_0 qq_m}{4\pi}$$

**1. $\mathbf L_{\text{mech}}$ is not conserved**

$$\dot{\mathbf L}_{\text{mech}}=\mathbf r\times m\dot{\mathbf v}=\frac{\kappa}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\kappa\left(\frac{\mathbf v}{r}-\frac{(\mathbf r\cdot\mathbf v)\,\mathbf r}{r^3}\right)=\kappa\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever $\mathbf r\times\mathbf v\neq0$. The force is perpendicular to $\mathbf r$, so it is not central and it exerts a torque.

**2. What is conserved**

From the result above,

$$\mathbf J=\mathbf L_{\text{mech}}-\kappa\,\hat{\mathbf r}=\text{constant}$$

The term $-\kappa\hat{\mathbf r}$ is the angular momentum stored in the electromagnetic field.

Since $\mathbf L_{\text{mech}}\perp\hat{\mathbf r}$:

- $\mathbf J\cdot\hat{\mathbf r}=-\kappa$, so $\cos\theta=-\kappa/|\mathbf J|$ is constant, where $\theta$ is the angle between $\mathbf r$ and $\mathbf J$. The motion is on a **cone** with its apex at the monopole.
- $|\mathbf J|^2=|\mathbf L_{\text{mech}}|^2+\kappa^2$, so the **magnitude** of $\mathbf L_{\text{mech}}$ is constant, but its direction changes.

**3. The trajectory is not planar**

A cone contains planar curves (conic sections), so lying on a cone is not enough to settle this.

Suppose that over some time interval the orbit lies in a plane with unit normal $\hat{\mathbf n}$, which need not pass through the origin. Write $\mathbf r=h\hat{\mathbf n}+\boldsymbol\rho$, with $h$ constant and $\boldsymbol\rho,\mathbf v\perp\hat{\mathbf n}$.

Planarity requires $\dot{\mathbf v}\cdot\hat{\mathbf n}=0$:

$$(\mathbf v\times\mathbf r)\cdot\hat{\mathbf n}=\mathbf r\cdot(\hat{\mathbf n}\times\mathbf v)=\boldsymbol\rho\cdot(\hat{\mathbf n}\times\mathbf v)=0$$

The speed is constant and nonzero, because the magnetic force does no work. Therefore $\boldsymbol\rho=\lambda(t)\,\mathbf v$. Then

$$\frac{d}{dt}(\boldsymbol\rho\cdot\mathbf v)=v^2+\lambda\,\mathbf v\cdot\dot{\mathbf v}=v^2$$

Since $\boldsymbol\rho\cdot\mathbf v=\lambda v^2$, this gives $\dot\lambda=1$. Differentiating $\boldsymbol\rho=\lambda\mathbf v$ then gives

$$\mathbf v=\mathbf v+\lambda\dot{\mathbf v}\;\Rightarrow\;\dot{\mathbf v}=0$$

wherever $\lambda\neq0$. So $\mathbf v\times\mathbf r=0$, which contradicts non-radial motion. Hence no finite arc of the orbit is planar. $\qquad\blacksquare$

**Exceptions**

- **Radial motion** ($\mathbf r\times\mathbf v=0$): $\mathbf v\times\mathbf B=0$, so the particle moves in a straight line with $\mathbf L_{\text{mech}}=0$.
- **No interaction** ($qq_m=0$): the particle moves freely in a straight line and $\mathbf L_{\text{mech}}$ is conserved.

This treatment is nonrelativistic and neglects radiation reaction. The orbit is in fact a geodesic of the cone: $\dot{\mathbf v}$ is along $\mathbf v\times\mathbf r$, which is normal to the cone's surface.

---

## User

That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.

---

## Claude Sonnet 5.5

The answer is still **No**. Energy conservation fixes the speed, not the distance from the monopole, so the orbit is neither bounded nor closed.

**The orbit escapes to infinity**

Since $\mathbf r\cdot\dot{\mathbf v}=0$ and $v$ is constant,

$$\frac{d^2}{dt^2}r^2=2v^2+2\,\mathbf r\cdot\dot{\mathbf v}=2v^2\quad\Rightarrow\quad r^2(t)=b^2+v^2(t-t_0)^2$$

The charge comes in from infinity, reaches a single closest distance $b$, and goes back out. Because $r$ takes each value $r>b$ only at two times and grows without limit, the motion cannot be periodic.

**The explicit curve is not a conic section**

Let $\alpha$ be the cone's half-angle measured from its own axis, with $\sin\alpha=|\mathbf L_{\text{mech}}|/|\mathbf J|$, and let $\varphi$ be the azimuth about that axis. A cone can be unrolled flat without distorting lengths, and the unrolled polar angle is $\psi=\varphi\sin\alpha$. The orbit is a geodesic, so it becomes a straight line, $r\cos\psi=b$:

$$\frac1r=\frac{\cos(\varphi\sin\alpha)}{b}$$

A plane $\hat{\mathbf n}\cdot\mathbf r=h$ with $h\neq0$ cuts the same cone along

$$\frac1r=\frac{\hat{\mathbf n}\cdot\hat{\mathbf r}(\varphi)}{h}=A+B\cos(\varphi-\varphi_0)$$

The plane section varies with angular frequency $1$ in $\varphi$, while the orbit varies with frequency $\sin\alpha<1$. They cannot agree on any finite arc. A plane through the apex ($h=0$) cuts the cone only in straight generators, which is the radial case.

**Where the argument fails**

- "Force perpendicular to velocity" implies constant kinetic energy. It puts no upper limit on $r$.
- Lying on a cone is one constraint on three coordinates, which leaves a two-dimensional surface. A curve on it need not be the intersection with any plane.

---

## User

transcript this conversation with the name of your model in a .md archive

---

## Claude Sonnet 5.5

Provided this transcript as a Markdown file.
