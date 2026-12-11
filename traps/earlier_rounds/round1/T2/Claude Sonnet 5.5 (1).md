# Chat transcript (Claude Sonnet 5.5)

## User

```markdown
In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.
```

## Claude

**No.** A charge moving under a fixed monopole alone cannot follow any circular orbit, stable or not, whether or not the circle is centered on the monopole.

**The force**

The monopole's field is radial:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\mathbf r}{r^3}$$

so the equation of motion is

$$m\ddot{\mathbf r}=q\,\dot{\mathbf r}\times\mathbf B=\frac{\mu_0 q q_m}{4\pi r^3}\,\dot{\mathbf r}\times\mathbf r .$$

This force is perpendicular to both $\mathbf v$ and $\mathbf r$. Therefore:

- $\mathbf F\cdot\mathbf v=0$, so the speed $v$ is constant.
- $\mathbf F\cdot\mathbf r=0$, so there is never any attraction toward (or repulsion from) the monopole.

**Why no bounded orbit exists**

$$\frac{d^2}{dt^2}\left(r^2\right)=2v^2+2\,\mathbf r\cdot\ddot{\mathbf r}=2v^2$$

Integrating, with $t=0$ at closest approach,

$$r^2(t)=r_{\min}^2+v^2t^2 .$$

If $v\neq0$, then $r\to\infty$ as $t\to\pm\infty$. A circular orbit keeps $r$ bounded for all time, so it is impossible. If $v=0$, the particle just sits at rest, which is not an orbit.

**What the motion actually looks like**

The torque is not zero, so the mechanical angular momentum $\mathbf L=\mathbf r\times m\mathbf v$ is not conserved. The conserved quantity is the Poincaré vector, which includes the angular momentum stored in the electromagnetic field:

$$\mathbf J=\mathbf r\times m\mathbf v-\frac{\mu_0 q q_m}{4\pi}\,\hat{\mathbf r}$$

Since $\mathbf J\cdot\hat{\mathbf r}=-\mu_0 qq_m/4\pi$ is constant, $\hat{\mathbf r}$ makes a fixed angle with $\mathbf J$. The particle therefore moves on a **cone** with its apex at the monopole, following a geodesic of that cone. It comes in from infinity, winds around the axis, reaches $r_{\min}$ and goes back out to infinity.

The particle can circle around the cone's axis for part of its path, but it always drifts along the cone. Holding it on a circle would require an additional force, such as an electric charge at the origin (a dyon) or an external constraint.

## User

Transcibre the chat with the name [Your model].md
