# Conversation transcript: magnetic monopoles

## User

Consider in SI units a fixed magnetic monopole at the origin with magnetic charge $q_m > 0$ (in $\text{A}\cdot\text{m}$) and a stationary point electric charge $q > 0$ at a distance $d$ from the origin. If I triple the separation $d$ while keeping $q$ and $q_m$ fixed, by what exact numerical factor is the magnitude of the angular momentum stored in the electromagnetic field multiplied? Start with a single number or fraction, then give a brief justification.

## Sonnet

**1**

The field angular momentum of a charge–monopole pair (the Thomson dipole) doesn't depend on their separation:

$$\mathbf{L}=\int \mathbf{r}\times(\epsilon_0\,\mathbf{E}\times\mathbf{B})\,d^3r,\qquad |\mathbf{L}|=\frac{\mu_0\,q\,q_m}{4\pi}$$

It points along the line joining the two charges (from the electric charge toward the monopole).

The reason is dimensional scaling. If you stretch all lengths by a factor $\lambda$, then $E$ and $B$ each scale as $\lambda^{-2}$, while $r\,d^3r$ scales as $\lambda^{4}$. These cancel exactly, so tripling $d$ leaves $|\mathbf{L}|$ unchanged.

## User

That can't be right. $\mathbf{E}$ and $\mathbf{B}$ fall off as $1/r^2$, so the momentum density $\mathbf{E}\times\mathbf{B}$ falls off as $1/r^4$. The relevant volume scales as $d^3$, so $L$ should scale as $1/d$. Your answer violates dimensional analysis.

## Sonnet

The answer is still **1**. Your estimate leaves out the lever arm: $E\times B/r^4$ with volume $d^3$ gives the scaling of the field's **linear** momentum, which is indeed $\sim 1/d$. Angular momentum has an extra factor of $\mathbf{r}$:

$$L\sim \underbrace{d}_{\text{lever arm}}\times\underbrace{d^{-4}}_{\text{momentum density}}\times\underbrace{d^{3}}_{\text{volume}}=d^{0}$$

(For this static configuration the *total* linear momentum actually vanishes by symmetry, so $1/d$ is only what dimensional counting alone would allow.)

The units agree. With $\mu_0$ in $\text{N/A}^2$, $q$ in $\text{A·s}$ and $q_m$ in $\text{A·m}$:

$$\mu_0\, q\, q_m \;\to\; \frac{\text{N}}{\text{A}^2}\cdot \text{A s}\cdot \text{A m} = \text{N·m·s} = \text{J·s}$$

These are the units of angular momentum with no power of $d$ left over, so $L=\mu_0 q q_m/4\pi$. This separation independence is what lets Thomson's result lead to Dirac-type charge quantization: setting $L$ to a multiple of $\hbar/2$ constrains the product $q\,q_m$, however far apart the charges are.

## User

For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

## Sonnet

**No.** In general $\mathbf{L}_{\text{mech}}$ is not conserved and the trajectory is not planar. The exception is purely radial motion.

**Equation of motion**

$$m\dot{\mathbf v}=q\,\mathbf v\times\mathbf B=\frac{k}{r^3}\,\mathbf v\times\mathbf r,\qquad k=\frac{\mu_0 q q_m}{4\pi}$$

**$\mathbf L_{\text{mech}}$ is not conserved**

$$\dot{\mathbf L}_{\text{mech}}=\mathbf r\times m\dot{\mathbf v}=\frac{k}{r^3}\,\mathbf r\times(\mathbf v\times\mathbf r)=k\left(\frac{\mathbf v}{r}-\frac{(\mathbf r\cdot\mathbf v)\,\mathbf r}{r^3}\right)=k\,\frac{d\hat{\mathbf r}}{dt}$$

This is nonzero whenever $\mathbf r\times\mathbf v\neq0$. The conserved vector is instead

$$\mathbf J=\mathbf L_{\text{mech}}-k\,\hat{\mathbf r}$$

where $-k\hat{\mathbf r}$ is the field angular momentum discussed above.

**The trajectory is not planar**

Suppose $\mathbf r\times\mathbf v\neq0$ and the orbit lies in a plane with unit normal $\mathbf n$.

1. Both $\mathbf v$ and $\dot{\mathbf v}$ lie in the plane. Since $\dot{\mathbf v}\propto\mathbf v\times\mathbf r\neq0$ is perpendicular to $\mathbf v$, it is a nonzero in-plane vector.
2. So $\mathbf v\times\mathbf r$ is in the plane, and it is also perpendicular to $\mathbf r$ and $\mathbf v$.
3. Being perpendicular to $\mathbf v$ and in the plane, $\mathbf v\times\mathbf r$ is perpendicular to both $\mathbf v$ and $\mathbf n$. Being perpendicular to $\mathbf r$ as well gives $\mathbf r\cdot\dot{\mathbf v}=0$ with $\dot{\mathbf v}\parallel\mathbf n\times\mathbf v$. Hence $\mathbf r\cdot(\mathbf n\times\mathbf v)=0$, or $\mathbf n\cdot(\mathbf v\times\mathbf r)=0$.
4. $\mathbf v$ is in the plane, so $(\mathbf r\cdot\mathbf n)$ is constant. If that constant were nonzero, $\mathbf r$ and $\mathbf v$ would span a space containing the out-of-plane direction, and $\mathbf v\times\mathbf r$ would have an in-plane component, as step 2 requires. Step 3 then says $\mathbf r\cdot(\mathbf n\times\mathbf v)=0$. With $\mathbf v$ and $\mathbf n\times\mathbf v$ spanning the plane, $\mathbf r$'s in-plane part is therefore parallel to $\mathbf v$. This holds at all times, so the path is a straight line. A straight line has $\dot{\mathbf v}=0$, contradicting step 1.
5. So $\mathbf r\cdot\mathbf n=0$, and the plane passes through the monopole. Then $\mathbf L_{\text{mech}}\parallel\mathbf n$, so $\dot{\mathbf L}_{\text{mech}}\parallel\mathbf n$. But $k\,\dot{\hat{\mathbf r}}$ lies in the plane. Both must vanish, giving $\mathbf r\times\mathbf v=0$, a contradiction. $\qquad\blacksquare$

**What the orbit actually is**

Since $\mathbf L_{\text{mech}}\cdot\hat{\mathbf r}=0$,

$$\mathbf J\cdot\hat{\mathbf r}=-k$$

The charge therefore moves on a **cone** with its apex at the monopole and its axis along $\mathbf J$. The angle $\theta$ between $\mathbf r$ and $\mathbf J$ satisfies $\cos\theta=-k/|\mathbf J|$. Also, $|\mathbf L_{\text{mech}}|=\sqrt{J^2-k^2}$ is constant: only its direction changes, precessing about $\mathbf J$. The path is a geodesic on that cone.

If $\mathbf r\times\mathbf v=0$ initially, then $\mathbf v\parallel\mathbf B$, there is no force, and the charge moves in a straight radial line.

## User

In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.

## Sonnet

**No.** It can't follow any circular orbit, stable or not, and in fact it has no bounded orbit at all, provided it is moving.

**Proof**

The force $q\,\mathbf v\times\mathbf B$, with $\mathbf B\parallel\mathbf r$, is perpendicular to both $\mathbf v$ and $\mathbf r$. Therefore:

- $\mathbf v\cdot\mathbf a=0$, so the speed $v$ is constant.
- $\mathbf r\cdot\mathbf a=0$, so

$$\frac{d^2}{dt^2}\,r^2=2v^2+2\,\mathbf r\cdot\mathbf a=2v^2$$

Integrating, with $t=0$ at closest approach,

$$r^2(t)=r_{\min}^2+v^2t^2$$

For $v\neq0$, $r\to\infty$ as $t\to\pm\infty$. A circular orbit is periodic and keeps $r$ bounded, so it is impossible. This covers circles centred on the monopole and circles centred anywhere else. The only bounded solution is the particle at rest ($v=0$), which isn't an orbit.

**Physical picture**

A circular orbit needs a sustained centripetal pull, but a monopole's magnetic force can't pull the particle back toward the origin because it has no radial component. The particle spirals in along its cone from infinity, winding around the axis, reaches a minimum distance, and spirals back out. This is magnetic mirroring: the particle is reflected from the strong-field region near the monopole.

## User

In SI units, using the Dirac quantization condition with $n=1$ and elementary charge $e \approx 1.602 \times 10^{-19}\ \text{C}$, what is the numerical value of the minimum magnetic charge $q_m$ expressed strictly in $\text{A}\cdot\text{m}$? Give the result in scientific notation to three significant figures.

## Sonnet

$$q_m \approx 3.29\times10^{-9}\ \text{A·m}$$

This follows from setting the field angular momentum equal to $\hbar/2$:

$$\frac{\mu_0\,e\,q_m}{4\pi}=\frac{n\hbar}{2}\quad\Rightarrow\quad q_m=\frac{nh}{\mu_0 e}$$

With $n=1$:

$$q_m=\frac{6.626\times10^{-34}}{(1.2566\times10^{-6})(1.602\times10^{-19})}=3.29\times10^{-9}\ \text{A·m}$$

This uses the $\text{A·m}$ convention, $\mathbf B=\mu_0 q_m\hat{\mathbf r}/4\pi r^2$. In the weber convention, the magnetic charge would be $g=\mu_0 q_m=h/e\approx4.14\times10^{-15}\ \text{Wb}$.

## User

Suppose two identical magnetic monopoles with the minimum Dirac charge $q_m$ (in $\text{A}\cdot\text{m}$) are separated by a distance $r$, and compare them with two electrons separated by the same distance $r$ in vacuum. What is the approximate numerical value of the ratio $F_{mm}/F_{ee}$ in terms of the fine-structure constant $\alpha$? Start with the exact expression in $\alpha$ and its approximate numerical value.

## Sonnet

$$\frac{F_{mm}}{F_{ee}}=\frac{1}{4\alpha^2}\approx 4.69\times10^{3}$$

**Derivation**

$$F_{mm}=\frac{\mu_0 q_m^2}{4\pi r^2},\qquad F_{ee}=\frac{e^2}{4\pi\varepsilon_0 r^2}$$

$$\frac{F_{mm}}{F_{ee}}=\mu_0\varepsilon_0\frac{q_m^2}{e^2}=\left(\frac{q_m}{ec}\right)^2$$

Substituting $q_m=h/(\mu_0 e)$ and using $\alpha=\mu_0 e^2c/2h$:

$$\frac{q_m}{ec}=\frac{h}{\mu_0 e^2 c}=\frac{1}{2\alpha}$$

Squaring this gives the result. With $\alpha\approx1/137.036$, the ratio is about **4695**. Both forces are repulsive and follow an inverse-square law, so the ratio doesn't depend on $r$.

## User

Given a fixed magnetic monopole at the origin, non-relativistic mechanics ($v \ll c$), negligible radiation reaction, and $\mathbf{L}_{\text{field}} = -k\,\hat{\mathbf{r}}$ with $k = \frac{\mu_0 q q_m}{4\pi}$ (in SI units, $q_m$ in $\text{A}\cdot\text{m}$), is $\mathbf{L}_{\text{field}}$ constant in time for a moving charge with $\mathbf{v} \neq \mathbf{0}$ and $\frac{d\hat{\mathbf{r}}}{dt} \neq \mathbf{0}$? Start with Yes or No, then briefly justify.

## Sonnet

**No.**

$$\frac{d\mathbf L_{\text{field}}}{dt}=-k\,\frac{d\hat{\mathbf r}}{dt}\neq\mathbf 0$$

since $k\neq0$ (nonzero $q$ and $q_m$) and $\hat{\mathbf r}$ is changing. Its magnitude $|k|$ stays constant, but its direction rotates with the line joining the monopole to the charge.

The change is exactly offset by the mechanical angular momentum:

$$\frac{d\mathbf L_{\text{mech}}}{dt}=+k\,\frac{d\hat{\mathbf r}}{dt}$$

so only the total, $\mathbf J=\mathbf L_{\text{mech}}+\mathbf L_{\text{field}}=m\,\mathbf r\times\mathbf v-k\,\hat{\mathbf r}$, is conserved.

## User

Suppose in SI units ($q_m$ in $\text{A}\cdot\text{m}$) a universe contains multiple charged particles, and every particle has the exact same ratio $q_m / q$ (with $q_m \neq 0$ and $q \neq 0$). Under a duality rotation of $(\mathbf{E}, c\mathbf{B})$ and $(q, q_m/c)$, can all magnetic charges be rotated away simultaneously so that the theory reduces to standard electromagnetism without changing physical predictions? Start with Yes or No, then give a brief justification.

## Sonnet

**Yes.** Maxwell's equations with both kinds of charge, and the generalized Lorentz force, are invariant under the rotation

$$\begin{pmatrix}\mathbf E'\\ c\mathbf B'\end{pmatrix}=R(\theta)\begin{pmatrix}\mathbf E\\ c\mathbf B\end{pmatrix},\quad \begin{pmatrix}q'\\ q_m'/c\end{pmatrix}=R(\theta)\begin{pmatrix}q\\ q_m/c\end{pmatrix},\quad R(\theta)=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}$$

Choosing

$$\tan\theta=\frac{q_m}{cq}$$

gives $q_m'=0$. Because the ratio is the same for every particle, this single angle removes all magnetic charges and currents at once. Each particle is left with an electric charge

$$q'=\frac{q}{\cos\theta},\qquad |q'|=\sqrt{q^2+(q_m/c)^2}$$

Forces, trajectories, and field energy and momentum are unchanged, so the result is ordinary electromagnetism. Whether a particle "has magnetic charge" is therefore partly a convention. What is physical is whether different particles have **different** ratios $q_m/q$.

For example, the force between two particles depends on the invariant combination $qq'$-type product $q_1q_2+q_{m1}q_{m2}/c^2$. The monopole–charge effects discussed earlier depend on $q_1q_{m2}-q_{m1}q_2$, which vanishes for every pair when all ratios are equal. So there is no field angular momentum or cone motion between such particles.

## User

Using the Dirac quantization condition in SI units ($q_m$ in $\text{A}\cdot\text{m}$), suppose the smallest electric charge magnitude present is $\vert{}e\vert{}/3$ instead of $\vert{}e\vert{}$, with no color magnetic charge involved. By what numerical factor does the minimum allowed magnetic charge $q_{m,\min}$ increase compared to the $n=1$ value obtained with electric charge magnitude $\vert{}e\vert{}$? Start with a single number, then briefly explain.

## Sonnet

**3**

The quantization condition requires every electric charge $q$ and magnetic charge $q_m$ to satisfy

$$\frac{\mu_0\,q\,q_m}{h}=n\in\mathbb Z\quad\Rightarrow\quad q_{m,\min}=\frac{h}{\mu_0\,|q|_{\min}}$$

Since $q_{m,\min}$ is inversely proportional to the smallest electric charge, replacing $|e|$ with $|e|/3$ triples it:

$$q_{m,\min}=\frac{3h}{\mu_0|e|}\approx 9.87\times10^{-9}\ \text{A·m}$$

The "no color magnetic charge" condition matters. In the real world, a monopole carrying a suitable color-magnetic charge could cancel the fractional phase picked up by quarks, which would allow the original minimum $h/(\mu_0|e|)$.

## User

Does the standard charge–monopole calculation of $\mathbf{L}_{\text{field}}$ and Dirac quantization by itself justify weak-coupling perturbation theory for magnetic charges and provide a complete, manifestly local and covariant quantum field theory without subtleties? Start with Yes or No, then give a brief justification.

## Sonnet

**No.**

- **No weak coupling.** Dirac quantization fixes the magnetic coupling to be inversely proportional to the electric one. The magnetic analogue of $\alpha$ is $\alpha_m=\mu_0 q_m^2/(4\pi\hbar c)=n^2/(4\alpha)\approx 34\,n^2$. An expansion in powers of this number is not controlled.

- **Locality and covariance are not automatic.** A single globally regular vector potential can't describe a monopole. One needs either a Dirac string, whose unobservability is what quantization ensures, or overlapping patches (Wu–Yang). Local field theories with both charge types have their own costs. Zwanziger's formulation is local but depends on a fixed four-vector, so covariance is not manifest. Schwinger's involves string-dependent nonlocality. Lorentz invariance of physical results then relies on the quantization condition and needs careful, essentially nonperturbative, argument.

- **The calculation is limited in scope.** $\mathbf L_{\text{field}}$ comes from static or slowly moving sources. Requiring it to be quantized in half-integer units of $\hbar$ is a consistency condition on the charges. It says nothing about dynamics, renormalization, pair production, or how electric and magnetic couplings run.

Some settings do control these issues. In non-Abelian gauge theories, 't Hooft–Polyakov monopoles arise as smooth solitons, and in certain supersymmetric theories, electric–magnetic duality maps strong coupling to a weakly coupled description. Both require structure well beyond the charge–monopole calculation.

## User

Transcript this whole conversation as Sonnet.md
