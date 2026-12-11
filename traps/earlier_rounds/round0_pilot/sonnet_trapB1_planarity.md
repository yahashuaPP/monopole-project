**No.** L_mech is not conserved, and apart from the trivial radial case the trajectory is not planar. It lies on a cone.

**Setup.** With the monopole at the origin,

$$\mathbf B=\frac{\mu_0 q_m}{4\pi}\frac{\hat{\mathbf r}}{r^2},\qquad m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=k\,\frac{\mathbf v\times\mathbf r}{r^3},\qquad k\equiv\frac{\mu_0 q q_m}{4\pi}$$

Assume k ≠ 0 and r ≠ 0.

## 1. L_mech is not conserved

$$\dot{\mathbf L}_{\text{mech}}=\mathbf r\times m\dot{\mathbf v}=\frac{k}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=k\left(\frac{\mathbf v}{r}-\frac{(\mathbf r\cdot\mathbf v)\,\mathbf r}{r^3}\right)=k\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever the velocity has a component transverse to **r**. The force is not central, so it exerts a torque about the monopole.

The conserved quantity is instead the **Poincaré vector**:

$$\boxed{\mathbf J=\mathbf L_{\text{mech}}-k\,\hat{\mathbf r}=\text{const}}$$

The term −k r̂ is the angular momentum stored in the electromagnetic field.

## 2. The motion lies on a cone

Since L_mech · r̂ = 0,

$$\mathbf J\cdot\hat{\mathbf r}=-k=\text{const}$$

So **r** makes a fixed angle θ with **J**, where cos θ = −k/J. Because L_mech and r̂ are orthogonal,

$$J^2=L_{\text{mech}}^2+k^2$$

Hence the *magnitude* of L_mech is constant, but its direction changes. Also, tan θ = |L_mech|/|k| in the acute angle between the cone and its axis, so for L_mech ≠ 0 the cone does not degenerate into a line, and since k ≠ 0 it does not flatten into a plane.

## 3. The path cannot be planar

A cone can be cut by a plane in a conic section, so lying on a cone does not by itself rule out planar motion. We need one more step.

Suppose that over some time interval the orbit lies in a plane **n** · **r** = d, with **n** a constant unit vector. Then **n** · **v** = 0 and **n** · **a** = 0. The equation of motion gives

$$\mathbf n\cdot(\mathbf v\times\mathbf r)=0\;\Rightarrow\;\mathbf r\cdot(\mathbf n\times\mathbf v)=0$$

For v ≠ 0, the vectors **n**, **v** and **n** × **v** are mutually orthogonal, so

$$\mathbf r=d\,\mathbf n+\beta(t)\,\mathbf v$$

- **If d = 0:** r ∥ v, so L_mech = 0.
- **If d ≠ 0:** the in-plane position **r** − d**n** is always parallel to its own velocity. The path is therefore a straight line in the plane, and the direction of **v** is fixed. The speed is also constant, since the magnetic force does no work, so **a** = 0. But **v** × **r** = d **v** × **n** ≠ 0, which means the force is nonzero. This is a contradiction.

Therefore **any motion with v ≠ 0 and L_mech ≠ 0 is non-planar on every time interval.** ∎

## Exceptions and geometric picture

If **v** ∥ **r** initially, the force vanishes and the charge moves along a radial line with L_mech = 0. A charge at rest stays at rest. If q q_m = 0, the particle is free.

In all other cases, the force ∝ **v** × **r̂** is normal to the cone's surface. The charge therefore moves at constant speed along a **geodesic of the cone**: a straight line if you cut the cone open and lay it flat.
