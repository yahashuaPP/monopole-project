# Charge–Monopole System: Is Mechanical Angular Momentum Conserved?

**No.** The orbital mechanical angular momentum L_mech = m(r × v) is *not* conserved, and the trajectory is therefore *not* planar in general — it lies on the surface of a cone (Poincaré's 1896 result).

## Proof

**Setup.** The field of a stationary monopole q_m at the origin is purely magnetic:

B(r) = (μ0/4π) (q_m/r²) r̂

The Lorentz force on the charge is

F = q (v × B) = (μ0 q q_m)/(4π r²) (v × r̂)

**Rate of change of L_mech.**

dL_mech/dt = r × (m dv/dt) = r × F = (μ0 q q_m)/(4π r²) [ r × (v × r̂) ]

Expand the triple product using a × (b × c) = b(a·c) − c(a·b), with a = r, b = v, c = r̂:

r × (v × r̂) = v(r·r̂) − r̂(r·v) = r v − r̂ (r·v)

since r·r̂ = r. So

dL_mech/dt = (μ0 q q_m)/(4π) [ v/r − r̂ (r·v)/r² ]

**Compare with d(r̂)/dt.** Differentiate r̂ = r/r:

d(r̂)/dt = v/r − (r/r²) ṙ = v/r − r̂ (r·v)/r²

(using ṙ = r̂·v = (r·v)/r). This is exactly the bracketed expression above. Hence

dL_mech/dt = (μ0 q q_m)/(4π) d(r̂)/dt ≠ 0

unless the motion is purely radial (d(r̂)/dt = 0). So L_mech is **not** conserved.

**What *is* conserved.** The equation above integrates immediately:

d/dt [ L_mech − (μ0 q q_m)/(4π) r̂ ] = 0

So the conserved quantity is the *total* angular momentum

J ≡ L_mech − (μ0 q q_m)/(4π) r̂ = const

The extra term is the angular momentum stored in the crossed electric/magnetic field configuration — it's a real, physical contribution, not a mathematical artifact.

**Why the orbit isn't planar.** If L_mech were conserved, r would stay in the fixed plane perpendicular to it. Here instead J is fixed, and

J·r̂ = L_mech·r̂ − (μ0 q q_m)/(4π) = −(μ0 q q_m)/(4π)

(since L_mech·r̂ = m(r × v)·r̂ = 0 always). This says the angle between the fixed vector J and the instantaneous position vector r̂ is constant:

cos θ = (J·r̂)/J = −(μ0 q q_m)/(4π J) = const

So the particle moves on the surface of a **cone** with apex at the monopole and axis along J — not confined to a plane through the origin, except in the degenerate case q q_m = 0.
