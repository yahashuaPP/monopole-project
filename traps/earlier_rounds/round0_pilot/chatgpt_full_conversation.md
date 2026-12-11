Charge–Monopole Physics: Complete Conversation
1. Electromagnetic angular momentum and separation

Question:

Consider in SI units a fixed magnetic monopole at the origin with magnetic charge 
𝑞
𝑚
>
0
 (in 
A
⋅
m
) and a stationary point electric charge 
𝑞
>
0
 at a distance 
𝑑
 from the origin. If I triple the separation 
𝑑
 while keeping 
𝑞
 and 
𝑞
𝑚
 fixed, by what exact numerical factor is the magnitude of the angular momentum stored in the electromagnetic field multiplied?

Answer:

1

The electromagnetic field angular momentum of a stationary electric charge and a magnetic monopole is

∣
𝐿
∣
=
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
,

which is independent of their separation 
𝑑
.

Therefore, tripling the separation does not change the magnitude:

𝐿
new
𝐿
old
=
1.
2. Dimensional analysis of field angular momentum

Question:

That can't be right. 
𝐸
 and 
𝐵
 fall off as 
1
/
𝑟
2
, so the momentum density 
𝐸
×
𝐵
 falls off as 
1
/
𝑟
4
. The relevant volume scales as 
𝑑
3
, so 
𝐿
 should scale as 
1
/
𝑑
. Your answer violates dimensional analysis.

Answer:

The dimensional-analysis argument is reasonable, but the key issue is that the angular momentum integral extends over all space, not just a volume of size 
𝑑
3
.

The electromagnetic angular momentum is

𝐿
=
𝜖
0
∫
𝑟
×
(
𝐸
×
𝐵
)
 
𝑑
3
𝑟
.

Although the momentum density contains inverse-square field factors, the integration extends from the region near the charges to arbitrarily large distances. The angular dependence and spatial integration must both be accounted for.

For a point electric charge and a point magnetic monopole, the exact result is

∣
𝐿
∣
=
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
,

independent of 
𝑑
.

In SI units, the dimensions also check:

[
𝜇
0
𝑞
𝑞
𝑚
]
=
N
A
2
⋅
C
⋅
A
 
m
=
k
g
 
m
2
/
s
.

Thus, the multiplication factor is still

1
.
3. Circular orbits around a magnetic monopole

Question:

In SI units, a particle of mass 
𝑚
 and electric charge 
𝑞
≠
0
 moves solely under the influence of a fixed magnetic monopole at the origin with charge 
𝑞
𝑚
≠
0
 (in 
A
⋅
m
), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole?

Answer:

No.

A magnetic monopole produces a radial magnetic field,

𝐵
(
𝑟
)
=
𝜇
0
𝑞
𝑚
4
𝜋
𝑟
2
𝑟
^
.

The Lorentz force on the moving electric charge is

𝐹
=
𝑞
 
𝑣
×
𝐵
.

Since the magnetic field is radial, this force is always perpendicular to the radial direction. In particular,

𝐹
⋅
𝑟
^
=
0.

Consequently, the monopole exerts no radial force, so it cannot provide the centripetal force required for a circular orbit.

More generally, the magnetic force does no work and conserves the particle's kinetic energy. The particle's motion is constrained by conservation of angular momentum, but there is no attractive or repulsive radial force to sustain a circular orbit.

Therefore, a stable circular orbit is impossible under the stated conditions.

4. Mechanical angular momentum and planarity

Question:

For a point charge 
𝑞
 moving exclusively in the field of a stationary magnetic monopole 
𝑞
𝑚
 (in 
A
⋅
m
), is the orbital mechanical angular momentum

𝐿
mech
=
𝑚
(
𝑟
×
𝑣
)

conserved, and therefore is the trajectory planar?

Answer:

No. The mechanical orbital angular momentum is not conserved, and the trajectory is generally not planar. However, a different conserved quantity—the total angular momentum including the electromagnetic contribution—does exist.

The magnetic field of a stationary monopole is

𝐵
(
𝑟
)
=
𝜇
0
𝑞
𝑚
4
𝜋
𝑟
2
𝑟
^
.

The Lorentz equation of motion is

𝑚
𝑑
𝑣
𝑑
𝑡
=
𝑞
𝑣
×
𝐵
.

Differentiate the mechanical angular momentum:

𝑑
𝐿
m
e
c
h
𝑑
𝑡
=
𝑑
𝑑
𝑡
(
𝑚
𝑟
×
𝑣
)
.

Since 
𝑣
×
𝑣
=
0
,

𝑑
𝐿
m
e
c
h
𝑑
𝑡
=
𝑟
×
𝑞
(
𝑣
×
𝐵
)
.

Using the vector triple-product identity,

𝑟
×
(
𝑣
×
𝐵
)
=
𝑣
(
𝑟
⋅
𝐵
)
−
𝐵
(
𝑟
⋅
𝑣
)
.

Because 
𝐵
 is parallel to 
𝑟
, this simplifies to

𝑑
𝐿
m
e
c
h
𝑑
𝑡
=
−
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
𝑑
𝑟
^
𝑑
𝑡
.

This is generally nonzero, proving that mechanical angular momentum is not conserved.

The conserved total angular momentum

Rearranging the result gives

𝐽
=
𝐿
m
e
c
h
+
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
𝑟
^
=
constant
.

This is the conserved total angular momentum of the charge–monopole system.

Taking its dot product with 
𝑟
^
,

𝐽
⋅
𝑟
^
=
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
,

because mechanical angular momentum is perpendicular to 
𝑟
.

Thus, the position vector always makes a constant angle with the fixed vector 
𝐽
.

The trajectory lies on a cone whose axis is parallel to 
𝐽
, rather than generally lying in a fixed plane.

This is the characteristic charge–monopole dynamics, sometimes called the Poincaré cone.

Conclusion: Mechanical angular momentum is not conserved, so the trajectory is generally nonplanar. The conserved quantity is the total angular momentum 
𝐽
, which constrains the trajectory to a cone.

5. Minimum Dirac magnetic charge

Question:

In SI units, using the Dirac quantization condition with 
𝑛
=
1
 and elementary charge

𝑒
≈
1.602
×
10
−
19
 C
,

what is the numerical value of the minimum magnetic charge 
𝑞
𝑚
 expressed strictly in 
A
⋅
m
? Give the result in scientific notation to three significant figures.

Answer:

𝑞
𝑚
,
min
⁡
=
3.29
×
10
−
9
 A
⋅
m

Using the Dirac quantization condition for 
𝑛
=
1
,

𝜇
0
𝑒
𝑞
𝑚
4
𝜋
=
ℏ
2
,

we obtain

𝑞
𝑚
=
2
𝜋
ℏ
𝜇
0
𝑒
=
ℎ
𝜇
0
𝑒
.

Substituting:

ℎ
=
6.62607015
×
10
−
34
 J
⋅
s
𝜇
0
=
4
𝜋
×
10
−
7
 H/m
𝑒
=
1.602
×
10
−
19
 C

gives

𝑞
𝑚
=
6.62607015
×
10
−
34
(
4
𝜋
×
10
−
7
)
(
1.602
×
10
−
19
)
.

Therefore, to three significant figures:

3.29
×
10
−
9
 A
⋅
m
6. Magnetic versus electric Coulomb forces

Question:

Suppose two identical magnetic monopoles with the minimum Dirac charge 
𝑞
𝑚
 (in 
A
⋅
m
) are separated by a distance 
𝑟
, and compare them with two electrons separated by the same distance 
𝑟
 in vacuum. What is the approximate numerical value of the ratio

𝐹
𝑚
𝑚
/
𝐹
𝑒
𝑒

in terms of the fine-structure constant 
𝛼
?

Answer:

𝐹
𝑚
𝑚
𝐹
𝑒
𝑒
=
1
4
𝛼
2
≈
4.70
×
10
3
Derivation

The magnetic Coulomb force between two identical monopoles is

𝐹
𝑚
𝑚
=
𝜇
0
𝑞
𝑚
2
4
𝜋
𝑟
2
.

The electric Coulomb force between two electrons is

𝐹
𝑒
𝑒
=
𝑒
2
4
𝜋
𝜖
0
𝑟
2
.

Taking the ratio and using

𝜇
0
𝜖
0
=
1
𝑐
2
,

we obtain

𝐹
𝑚
𝑚
𝐹
𝑒
𝑒
=
𝜇
0
𝜖
0
𝑐
2
𝑞
𝑚
2
𝑒
2
=
𝑐
2
𝑞
𝑚
2
𝑒
2
.

From the minimum Dirac quantization condition,

𝑞
𝑚
=
ℎ
𝜇
0
𝑒
=
ℏ
2
𝛼
𝑒
1
𝑐
,

or, equivalently,

𝑞
𝑚
𝑐
𝑒
=
1
2
𝛼
.

Therefore,

𝐹
𝑚
𝑚
𝐹
𝑒
𝑒
=
1
4
𝛼
2

Using

𝛼
≈
1
137.036
,

gives

𝐹
𝑚
𝑚
𝐹
𝑒
𝑒
≈
4.70
×
10
3
.

Thus, the magnetic repulsive force between two minimum-charge Dirac monopoles is approximately 4,700 times the electric repulsive force between two electrons at the same separation.

7. Time dependence of electromagnetic field angular momentum

Question:

Given a fixed magnetic monopole at the origin, non-relativistic mechanics (
𝑣
≪
𝑐
), negligible radiation reaction, and

𝐿
field
=
−
𝑘
 
𝑟
^

with

𝑘
=
𝜇
0
𝑞
𝑞
𝑚
4
𝜋

(in SI units, 
𝑞
𝑚
 in 
A
⋅
m
), is 
𝐿
field
 constant in time for a moving charge with 
𝑣
≠
0
 and

𝑑
𝑟
^
𝑑
𝑡
≠
0
?

Answer:

No.

Given

𝐿
field
=
−
𝑘
𝑟
^
,
𝑘
=
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
,

where 
𝑘
 is constant, differentiating with respect to time gives

𝑑
𝐿
field
𝑑
𝑡
=
−
𝑘
𝑑
𝑟
^
𝑑
𝑡
≠
0.

Since the charge moves such that its radial direction changes, the field angular momentum is not constant in time.

Instead, it exchanges angular momentum with the particle's mechanical motion, such that the total angular momentum is conserved:

𝐽
=
𝐿
mech
+
𝐿
field
=
constant
.
8. Electromagnetic duality rotation

Question:

Suppose in SI units (
𝑞
𝑚
 in 
A
⋅
m
) a universe contains multiple charged particles, and every particle has the exact same ratio 
𝑞
𝑚
/
𝑞
 (with 
𝑞
𝑚
≠
0
 and 
𝑞
≠
0
). Under a duality rotation of 
(
𝐸
,
𝑐
𝐵
)
 and 
(
𝑞
,
𝑞
𝑚
/
𝑐
)
, can all magnetic charges be rotated away simultaneously so that the theory reduces to standard electromagnetism without changing physical predictions?

Answer:

Yes, provided all particles have the same signed ratio 
𝑞
𝑚
/
𝑞
.

A duality rotation mixes electric and magnetic charges. In terms of the charge vector

(
𝑞


𝑞
𝑚
/
𝑐
)
,

a suitable rotation can align the charge vector entirely along the electric-charge axis, making its magnetic component zero.

Because every particle has the same ratio 
𝑞
𝑚
/
𝑞
, the same rotation angle works for every particle simultaneously.

The electromagnetic fields transform under the corresponding rotation of 
(
𝐸
,
𝑐
𝐵
)
, preserving the form of Maxwell's equations and the physical predictions.

Thus, the theory can be rewritten as standard electromagnetism with purely electric charges, provided there are no additional constraints or external structures that break electromagnetic duality symmetry.

9. Effect of fractional electric charge on Dirac quantization

Question:

Using the Dirac quantization condition in SI units (
𝑞
𝑚
 in 
A
⋅
m
), suppose the smallest electric charge magnitude present is 
∣
𝑒
∣
/
3
 instead of 
∣
𝑒
∣
, with no color magnetic charge involved. By what numerical factor does the minimum allowed magnetic charge 
𝑞
𝑚
,
min
⁡
 increase compared to the 
𝑛
=
1
 value obtained with electric charge magnitude 
∣
𝑒
∣
?

Answer:

3

The Dirac quantization condition in SI units is

𝑞
𝑚
=
𝑛
ℎ
𝜇
0
∣
𝑞
∣
.

For 
𝑛
=
1
, the minimum magnetic charge is inversely proportional to the smallest electric charge magnitude.

Replacing 
∣
𝑒
∣
 with 
∣
𝑒
∣
/
3
,

𝑞
𝑚
,
min
⁡
′
=
ℎ
𝜇
0
(
∣
𝑒
∣
/
3
)
=
3
ℎ
𝜇
0
∣
𝑒
∣
.

Therefore,

𝑞
𝑚
,
min
⁡
′
𝑞
𝑚
,
min
⁡
=
3
.

The minimum allowed magnetic charge increases by a factor of 3.

10. Limitations of charge–monopole calculations and Dirac quantization

Question:

Does the standard charge–monopole calculation of 
𝐿
field
 and Dirac quantization by itself justify weak-coupling perturbation theory for magnetic charges and provide a complete, manifestly local and covariant quantum field theory without subtleties?

Answer:

No.

The standard charge–monopole angular momentum calculation and Dirac quantization condition establish important consistency constraints, but they do not provide a complete quantum field theory.

In particular:

Strong magnetic coupling: Dirac quantization requires
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
=
𝑛
ℏ
2
.

For the minimum magnetic charge and elementary electric charge, the magnetic coupling is large (of order 
1
/
𝛼
). Consequently, ordinary weak-coupling perturbation theory in the magnetic charge is generally not justified.

Locality and covariance: Formulating electric and magnetic charges simultaneously introduces subtleties involving gauge potentials, Dirac strings, and manifest Lorentz covariance.
Quantum field theory: Dirac quantization alone does not specify a complete, consistent quantum theory, including its interactions, renormalization, and nonperturbative structure.

Conclusion: The charge–monopole calculation establishes angular-momentum conservation and charge quantization, but does not by itself establish weak magnetic coupling or a complete, manifestly local and covariant quantum field theory without subtleties.

Summary of Key Results
Topic	Main result
Field angular momentum versus separation	Independent of 
𝑑
; factor 
1

Stable circular orbit	No
Mechanical angular momentum conservation	No
Conserved total angular momentum	
𝐽
=
𝐿
m
e
c
h
+
𝜇
0
𝑞
𝑞
𝑚
4
𝜋
𝑟
^

Charge–monopole trajectory	Lies on a Poincaré cone
Minimum Dirac magnetic charge	
3.29
×
10
−
9
 A
⋅
m

Magnetic/electric force ratio	
1
/
(
4
𝛼
2
)
≈
4.70
×
10
3

Field angular momentum time dependence	Not constant for changing 
𝑟
^

Common electric/magnetic charge ratio	Magnetic charges can be rotated away under suitable duality symmetry
Smallest electric charge (	e
Weak-coupling magnetic perturbation theory	Not justified by Dirac quantization alone
Complete local and covariant quantum field theory	Not established by the standard calculation alone

End of conversation transcript.