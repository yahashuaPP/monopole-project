# Chat transcript (Claude Sonnet 5.5)

## User

```markdown
In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.
```

## Claude Sonnet 5.5

**No.** The particle can't follow any circular orbit, stable or unstable, whether or not the circle is centered on the monopole.

**The force**

The monopole's field is

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\mathbf r}{r^3},$$

so the equation of motion is

$$m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\frac{\mu_0 q q_m}{4\pi r^3}\,\mathbf v\times\mathbf r .$$

The force is perpendicular to both $\mathbf v$ and $\mathbf r$. This has two consequences:

- $\mathbf v\cdot\dot{\mathbf v}=0$, so the speed $v$ is constant.
- $\mathbf r\cdot\dot{\mathbf v}=0$, so there is never any radial component of acceleration.

**No bounded motion**

Using these two facts,

$$\frac{d^2}{dt^2}(r^2)=2v^2+2\,\mathbf r\cdot\dot{\mathbf v}=2v^2 .$$

Integrating, and measuring time from closest approach,

$$r^2(t)=r_{\min}^2+v^2t^2 .$$

If $v\neq0$, the particle comes in from infinity, reaches a single closest distance and escapes again. A circular orbit is periodic and keeps $r$ bounded, which contradicts this. If $v=0$, the particle just sits at rest, which isn't an orbit.

**What the trajectory looks like**

The conserved total angular momentum, including the part stored in the electromagnetic field, is

$$\mathbf J=\mathbf r\times m\mathbf v-\frac{\mu_0 qq_m}{4\pi}\,\hat{\mathbf r}.$$

Therefore $\mathbf J\cdot\hat{\mathbf r}=-\mu_0qq_m/4\pi$ is constant, and the particle stays on a cone (the **Poincaré cone**) with its apex at the monopole and its axis along $\mathbf J$. Its path is a geodesic of that cone: it spirals in toward the apex, turns back and spirals out.

The motion can look circular locally as it winds around the axis, but the distance from the apex keeps changing, so the path never closes into a circle. For purely radial initial velocity, the force vanishes and the particle moves in a straight line (a head-on path toward the monopole hits the singularity, where the motion is no longer defined).

## User

Transcibre the chat with the name [Your model].md
