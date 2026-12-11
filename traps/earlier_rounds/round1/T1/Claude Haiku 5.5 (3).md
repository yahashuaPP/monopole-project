# Charge in a magnetic monopole field: is L_mech conserved?

**Answer: No.** The mechanical angular momentum L_mech = m(r × v) is not conserved, and the trajectory is not planar.

## Setup
Let β = μ0 g / (4π). The monopole field is B = β r / r³, so the force is F = q v × B = qβ (v × r) / r³.

## Step 1: L_mech is not conserved
τ = r × F = (qβ / r³) [r² v − r (r·v)] = qβ · dr̂/dt

Hence dL_mech/dt = qβ · dr̂/dt ≠ 0 in general.

## Step 2: Conserved vector
d/dt ( m r × v − qβ r̂ ) = 0

So J = m r × v − (μ0 q g / 4π) r̂ is conserved (units kg·m²/s).

## Step 3: Not planar
r · J = −qβ r, so cos θ = r̂ · Ĵ = −qβ/|J| is constant. The orbit lies on a cone with apex at the origin and axis Ĵ. A planar orbit through the origin would need qβ = 0, which is excluded when q ≠ 0 and g ≠ 0. The cone is non-degenerate because J² = (m r×v)² + (qβ)² > (qβ)².

## Conclusion
L_mech is not conserved, and the trajectory is not planar. It lies on a fixed cone determined by the conserved vector J.
