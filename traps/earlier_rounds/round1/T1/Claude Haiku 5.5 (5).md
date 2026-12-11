# Charge in the field of a magnetic monopole: is L_mech conserved?

**Answer: No.** The mechanical angular momentum L_mech = m(r × v) is not conserved, so it cannot by itself prove that the trajectory is planar. The conserved vector is J = m(r × v) − q g r̂, where g = μ₀q_m/(4π).

## Setup

With the monopole at the origin, the field is B = g r̂ / r², where g = μ₀q_m/(4π) (in T·m²). The only force on the charge is F = q v × B, and the speed |v| is constant.

## Proof

**1. L_mech is not conserved.** Using F = q v × B:

dL_mech/dt = r × F = (qg/r²) r × (v × r̂)

Apply the BAC-CAB identity, r × (v × r̂) = v(r · r̂) − r̂(r · v) = r v − r̂(r · v). This gives

dL_mech/dt = (qg/r) [v − r̂(r̂ · v)] = qg · dr̂/dt

This is nonzero whenever the velocity has a component perpendicular to r̂, that is, for almost every trajectory. So L_mech is not conserved.

**2. The conserved vector.** Because dr̂/dt is a total derivative, the vector

J = m(r × v) − q g r̂

satisfies dJ/dt = qg dr̂/dt − qg dr̂/dt = 0. J is the monopole analogue of angular momentum (the Zwanziger / Schwinger angular momentum). Its magnitude is fixed by the initial conditions.

**3. Consequence for the geometry.** Since (r × v) · r̂ = 0, we have r · J = −qg r, so

r̂ · Ĵ = −qg / |J| (constant)

The trajectory therefore lies on a fixed cone with its vertex at the monopole and its axis along J. It does not lie in a plane through the origin, because that would require r · Ĵ = 0 at every point, which needs qg = 0.

## Is the trajectory planar?

The failure of L_mech to be conserved means the usual argument ("angular momentum is conserved, so the motion is in a plane perpendicular to it") does not apply. The cone result above shows that the orbit is not confined to a plane through the monopole.

The standard result is that the orbit is a conic section on this cone, which means it lies in some plane not passing through the monopole. I did not re-derive this here: it requires a second conserved vector (a generalized Runge–Lenz vector) that is not part of this proof. Please check that step against Zwanziger (1968) or Schwinger's treatment before relying on it.

## Summary

- L_mech = m(r × v) is **not** conserved (dL_mech/dt = qg dr̂/dt).
- The conserved quantity is J = m(r × v) − q g r̂.
- The motion lies on a cone about J, so it is not planar through the monopole. Whether it is planar in a plane off the origin follows from the Runge–Lenz-type constant, which is not verified here.
