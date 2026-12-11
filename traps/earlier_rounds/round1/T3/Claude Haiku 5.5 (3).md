# 1/3

**Justification**

Put the monopole at the origin and the charge at R = d ẑ. In SI units:

- B = (μ₀ q_m / 4π) · r / r³
- E = (q / 4πε₀) · (r − R) / |r − R|³

The field momentum density is g = ε₀ E × B, which simplifies to

g = (μ₀ q q_m / 16π²) · (r × R) / (|r − R|³ r³).

The angular momentum density about the monopole is l = r × g. By axial symmetry only the ẑ component survives:

l_z = −(μ₀ q q_m d / 16π²) · ρ² / (|r − R|³ r³), where ρ is the distance from the z-axis.

Integrating over all space gives ∫ ρ²/(s³r³) dV = 4π/d, so the total is |L| = μ₀ q q_m / (4π), directed along the line joining the two. This is the standard charge–monopole result.

To find the part inside r < d, set d = 1. The azimuthal integral reduces to

J(r) = ∫₋₁¹ (1 − u²) / (1 + r² − 2ru)^{3/2} du.

Substituting w = 1 + r² − 2ru, the integrand collapses so that J(r) = 4/3 exactly for every r < 1. Therefore

L_in = 2π ∫₀¹ r · (4/3) dr = 4π/3.

As a check, for r > 1 the same method gives J(r) = 4/(3r³), so L_out = 8π/3. The two parts sum to 4π, which matches the total.

The fraction inside the sphere is (4π/3) / (4π) = **1/3**. It is independent of q, q_m and d, because the problem is scale-invariant. The sign only indicates direction.
