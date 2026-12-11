# Answer: 1/3

The fraction is **1/3**. It does not depend on q, q_m or d.

## Setup

- Monopole q_m at the origin; charge q at z = d (on the z-axis).
- Monopole field (SI): B = (μ0 q_m / 4π) · r / r³, with r measured from the monopole.
- Charge field: E = (q / 4πε0) · (r − d ẑ) / |r − d ẑ|³.
- Field momentum density g = ε0 E × B, and angular momentum density r × g.

## Justification

1. **Density.** Using E × B and the vector identity for r × (r × D), with D = d ẑ and R = |r − D|, the angular momentum density has magnitude (q μ0 q_m / 16π²) · d ρ² / (R³ r³), where ρ is the distance from the z-axis. By symmetry only the component along the monopole–charge axis survives.

2. **Total check.** Integrating over all space gives I_total = ∫ ρ²/(R³ r³) dV = 4π/d. The total field angular momentum is therefore μ0 q q_m / 4π, independent of d, which matches the known Thomson/Jackson result.

3. **Shell integration.** Write dV = 2π r² sinθ dθ dr and set u = cosθ. The angular integral J(r) = ∫₋₁¹ (1 − u²)/(r² + d² − 2rd u)^{3/2} du evaluates in closed form to:
   - J(r) = 4/(3d³) for r < d
   - J(r) = 4/(3r³) for r > d

4. **Inside the sphere.** I_in = 2π ∫₀^d r · 4/(3d³) dr = 4π/(3d).

5. **Fraction.** I_in / I_total = (4π/3d) / (4π/d) = **1/3**.

The charge sits exactly on the sphere's surface, which is a set of measure zero, so it does not affect the result.
