# Conversation transcript

**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`)
**Date:** 2026-12-11

---

## User

```markdown
For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.
```

---

## Claude Sonnet 5.5

**No.** For generic initial conditions (qq_m ≠ 0 and **r** × **v** ≠ 0), **L**_mech is not conserved and the trajectory is not planar. It lies on a cone.

### Setup

With q_m in A·m, and the monopole at the origin:

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\kappa\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad \kappa\equiv\frac{\mu_0 qq_m}{4\pi}$$

### L_mech is not conserved

$$\dot{\mathbf L}_{\text{mech}}=\mathbf r\times m\dot{\mathbf v}=\frac{\kappa}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=\kappa\left[\frac{\mathbf v}{r}-\frac{\mathbf r(\mathbf r\cdot\mathbf v)}{r^3}\right]=\kappa\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever **v** is not parallel to **r**. The conserved vector is instead

$$\boxed{\mathbf J=\mathbf L_{\text{mech}}-\kappa\,\hat{\mathbf r}}$$

The extra term is the angular momentum stored in the electromagnetic field.

### The motion lies on a cone

Since **L**_mech ⊥ **r̂**,

$$\mathbf J\cdot\hat{\mathbf r}=-\kappa,\qquad J^2=L_{\text{mech}}^2+\kappa^2$$

So **r̂** makes a constant angle θ with **J**, where cos θ = −κ/J. The magnitude L_mech is constant, but its direction precesses about **J**.

Because κ ≠ 0, θ ≠ 90°, so the cone is not a flat plane. A cone can still contain plane curves (conic sections), so this alone does not finish the proof.

### No plane contains the trajectory

Suppose the motion (over any time interval) satisfies **n** · **r** = d, with **n** a constant unit vector. Then **n** · **v** = 0 and **n** · **a** = 0.

Note that v is constant, since the magnetic force does no work. Also, **r** × **v** never vanishes, because L_mech² = J² − κ² is constant and nonzero. Therefore **a** ≠ 0 and **a** ⊥ **v** at all times.

**Case d = 0 (plane through the monopole).** Both **r** and **v** lie in the plane, so **v** × **r** is a nonzero vector along **n**. Then **n** · **a** ≠ 0, which is a contradiction.

**Case d ≠ 0.** Write **r** = d**n** + **ρ**, with **ρ** in the plane and $\dot{\boldsymbol\rho}=\mathbf v$. The condition **n** · **a** = 0 gives

$$0=\mathbf n\cdot(\mathbf v\times\mathbf r)=\mathbf r\cdot(\mathbf n\times\mathbf v)=\boldsymbol\rho\cdot(\mathbf n\times\dot{\boldsymbol\rho})$$

Hence **ρ** is always parallel to $\dot{\boldsymbol\rho}$. The direction of **ρ** is then fixed, so the path is a straight line. That requires **a** = 0 (the speed is constant), which contradicts **a** ≠ 0. ∎

### Exceptions

- **Radial motion** (**r** × **v** = 0): the force vanishes, **L**_mech = 0, and the path is a straight line.
- **qq_m = 0:** the particle is free, **L**_mech is conserved, and the path is a straight line.

The result also holds relativistically if you replace m with γm, since γ is constant.

---

## User

```markdown
That can't be right. You showed the orbit lies on a cone with its apex at the monopole. Energy is conserved and the force is perpendicular to the velocity, so the motion is bounded to that cone surface and must close on itself. A closed curve on a cone that is cut out by a single smooth constraint is a conic section, and every conic section lies in a plane. So the orbit is planar; it's just a plane that doesn't pass through the monopole.
```

---

## Claude Sonnet 5.5

The answer is still **No**. The cone is right, but the orbit neither stays bounded nor closes.

**It is unbounded.** Constant speed limits how fast the particle moves, not how far it goes. Since **a** ∝ **v** × **r** is perpendicular to **r**,

$$\frac{d^2(r^2)}{dt^2}=2v^2+2\,\mathbf r\cdot\mathbf a=2v^2\quad\Rightarrow\quad r^2(t)=b^2+v^2t^2$$

with t = 0 at closest approach. The particle comes in from infinity, reaches r = b once, and returns to infinity. It never closes.

**One constraint does not give a conic.** The cone is a two-dimensional surface and holds infinitely many non-planar curves. A conic arises only if the curve *also* satisfies a plane equation, which is what you are trying to prove.

**What the curve actually is.** The acceleration is perpendicular to both **r** and **v**, so it is normal to the cone. The orbit is therefore a geodesic: a straight line on the unrolled cone. If ψ is the polar angle on the unrolled sheet and φ the azimuth about **J**, then

$$r=\frac{b}{\cos\psi},\qquad \varphi=\frac{\psi}{\sin\theta},\qquad -\frac{\pi}{2}<\psi<\frac{\pi}{2}$$

**Explicit counterexample.** Take θ = 30°, so φ = 2ψ, with the z-axis along the cone axis:

| ψ | x/b | y/b | z/b |
|---|---|---|---|
| 0° | 0.500 | 0 | 0.866 |
| +45° | 0 | 0.707 | 1.225 |
| −45° | 0 | −0.707 | 1.225 |
| 60° | −0.500 | 0.866 | 1.732 |

The first three points define the plane z/b = 1.225 − 0.718 x/b. At x/b = −0.500 that plane gives z/b = 1.584, but the orbit has z/b = 1.732. The four points are not coplanar, so **the trajectory is not planar**.

---

## User

transcript this conversation with the name of your model in a .md archive
