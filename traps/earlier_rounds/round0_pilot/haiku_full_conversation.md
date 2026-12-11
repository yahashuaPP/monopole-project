# Transcript: Magnetic monopole and Dirac quantization (Haiku)

---

**User:** Consider in SI units a fixed magnetic monopole at the origin with magnetic charge $q_m > 0$ (in $\text{A}\cdot\text{m}$) and a stationary point electric charge $q > 0$ at a distance $d$ from the origin. If I triple the separation $d$ while keeping $q$ and $q_m$ fixed, by what exact numerical factor is the magnitude of the angular momentum stored in the electromagnetic field multiplied? Start with a single number or fraction, then give a brief justification.

**Assistant:** **1**

The field angular momentum is $\mathbf{L}_{\text{field}} = \varepsilon_0\int \mathbf{r}\times(\mathbf{E}\times\mathbf{B})\,dV$. For a point charge $q$ and a monopole $q_m$ separated by $d$, this integral gives $|\mathbf{L}| = \dfrac{\mu_0 |q q_m|}{4\pi}$, which contains no $d$. The result is a fixed, direction-dependent quantity: it points along the line joining the charge and the monopole. Tripling $d$ leaves it unchanged.

Dimensional check: $\mu_0 q q_m$ has units of J·s, the units of angular momentum, and $d$ is the only length in the problem. Since $d$ cannot enter the result, the only possible form is $\mu_0 q q_m/(4\pi)$ times a pure number, so the factor is $(3)^0 = 1$.

---

**User:** That can't be right. $\mathbf{E}$ and $\mathbf{B}$ fall off as $1/r^2$, so the momentum density $\mathbf{E}\times\mathbf{B}$ falls off as $1/r^4$. The relevant volume scales as $d^3$, so $L$ should scale as $1/d$. Your answer violates dimensional analysis.

**Assistant:** The scaling argument has a flaw: it treats $r$ in $\mathbf{r}\times(\mathbf{E}\times\mathbf{B})$ as fixed, but it is a lever arm. Including it, the integrand scales as

$$\mathbf{r}\times(\mathbf{E}\times\mathbf{B}) \sim d \cdot \frac{1}{d^2}\cdot\frac{1}{d^2} = \frac{1}{d^3},$$

and the volume element scales as $d^3$. So $L \sim d^0$. The integral is dominated by $r \sim d$, not by a fixed region far from the charge.

Your $1/r^4$ falloff of $\mathbf{E}\times\mathbf{B}$ is correct only for the leading far-field term, and that term vanishes. Far away, $\mathbf{E}$ is radial from the origin to leading order, as is $\mathbf{B}$, so $\mathbf{E}\times\mathbf{B} \approx 0$ at order $1/R^4$. The first nonvanishing piece goes like $d/R^5$, and then $\mathbf{r}\times(\mathbf{E}\times\mathbf{B}) \sim d/R^4$. The integral $\int R^2\,dR\,(d/R^4)$ converges, with its value set by $R\sim d$.

Dimensional analysis confirms this. The only constants are $q$, $q_m$, $\mu_0$, and $\varepsilon_0$, and $\mu_0 q q_m$ already has units of angular momentum, so $L = \mu_0 q q_m/(4\pi)$ times a pure number, with no $d$. The exact coefficient $\mu_0 q q_m/(4\pi)$ is the standard Thomson result for this configuration, and it gives a factor of $1$ when $d$ is tripled.

---

**User:** For a point charge $q$ moving exclusively in the field of a stationary magnetic monopole $q_m$ (in $\text{A}\cdot\text{m}$), is the orbital mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ conserved, and therefore is the trajectory planar? Start with Yes or No, and then prove your answer.

**Assistant:** **No.** $\mathbf{L}_{\text{mech}}$ is not conserved, and the trajectory is not planar. What is conserved is a modified vector.

**Setup.** Put the monopole at the origin, so $\mathbf{B} = \dfrac{\mu_0 q_m}{4\pi}\dfrac{\hat{\mathbf r}}{r^2}$. The Lorentz force is $\mathbf F = q\,\mathbf v\times\mathbf B$. Define $k \equiv \dfrac{\mu_0 q q_m}{4\pi}$, so

$$\mathbf F = \frac{k}{r^2}\,\mathbf v\times\hat{\mathbf r}.$$

**Step 1: $\mathbf L_{\text{mech}}$ is not conserved.** The torque about the origin is

$$\frac{d\mathbf L_{\text{mech}}}{dt} = \mathbf r\times\mathbf F = \frac{k}{r^2}\,\mathbf r\times(\mathbf v\times\hat{\mathbf r}).$$

Using $\mathbf a\times(\mathbf b\times\mathbf c) = \mathbf b(\mathbf a\cdot\mathbf c)-\mathbf c(\mathbf a\cdot\mathbf b)$ with $\mathbf a=\mathbf r$, $\mathbf b=\mathbf v$, $\mathbf c=\hat{\mathbf r}$:

$$\mathbf r\times(\mathbf v\times\hat{\mathbf r}) = \mathbf v\,r - \hat{\mathbf r}\,(\mathbf r\cdot\mathbf v) = r\left[\mathbf v - \hat{\mathbf r}(\hat{\mathbf r}\cdot\mathbf v)\right].$$

Hence

$$\frac{d\mathbf L_{\text{mech}}}{dt} = \frac{k}{r}\left[\mathbf v - \hat{\mathbf r}(\hat{\mathbf r}\cdot\mathbf v)\right].$$

This is nonzero whenever $k\neq 0$ and the velocity has a component perpendicular to $\hat{\mathbf r}$, which is the generic case. So $\mathbf L_{\text{mech}}$ changes in time.

**Step 2: A different vector is conserved.** Since $\dfrac{d\hat{\mathbf r}}{dt} = \dfrac{1}{r}\left[\mathbf v - \hat{\mathbf r}(\hat{\mathbf r}\cdot\mathbf v)\right]$, the torque above equals $k\,\dfrac{d\hat{\mathbf r}}{dt}$. Therefore

$$\mathbf J \equiv \mathbf L_{\text{mech}} - k\,\hat{\mathbf r} = m\,\mathbf r\times\mathbf v - k\,\hat{\mathbf r}$$

satisfies $\dfrac{d\mathbf J}{dt} = 0$. This is the standard conserved quantity for a charge in a monopole field.

**Step 3: The trajectory is not planar.** Dot $\mathbf J$ with $\mathbf r$. The term $\mathbf r\cdot(\mathbf r\times\mathbf v)$ vanishes, so

$$\mathbf r\cdot\mathbf J = -k\,r \quad\Longrightarrow\quad \hat{\mathbf r}\cdot\hat{\mathbf J} = -\frac{k}{|\mathbf J|}.$$

The constant $\hat{\mathbf r}\cdot\hat{\mathbf J}$ fixes the angle between the position vector and the fixed axis $\hat{\mathbf J}$. So the particle moves on a cone with apex at the monopole, not on a plane. A plane through the origin would require $\hat{\mathbf r}\cdot\hat{\mathbf J} = 0$, which would force $k=0$. Since $k = \mu_0 q q_m/4\pi \neq 0$ for $q, q_m \neq 0$, the trajectory cannot be planar.

---

**User:** In SI units, a particle of mass $m$ and electric charge $q \neq 0$ moves solely under the influence of a fixed magnetic monopole at the origin with charge $q_m \neq 0$ (in $\text{A}\cdot\text{m}$), with no external fields or radiation. Can the particle describe a stable circular orbit around the monopole? Start with Yes or No, and then explain why.

**Assistant:** **No.** A stable circular orbit centered on the monopole is impossible, and in fact no circular orbit centered there exists at all.

**Why.** From the previous result, the conserved vector $\mathbf J = m\,\mathbf r\times\mathbf v - k\,\hat{\mathbf r}$, with $k = \mu_0 q q_m/4\pi \neq 0$, obeys

$$\hat{\mathbf r}\cdot\hat{\mathbf J} = -\frac{k}{|\mathbf J|} \quad\text{(a constant, nonzero)}$$

at every point of the motion.

Suppose the particle moved on a circle centered at the origin. That circle lies in a plane $P$ through the origin, and its points $\hat{\mathbf r}$ sweep out a great circle of directions in $P$. For $\hat{\mathbf r}\cdot\hat{\mathbf J}$ to stay constant as $\hat{\mathbf r}$ goes around that great circle, the projection of $\hat{\mathbf J}$ onto $P$ must vanish. So $\hat{\mathbf J}$ is normal to $P$, and then $\hat{\mathbf r}\cdot\hat{\mathbf J} = 0$ for every point on the orbit. This contradicts $\hat{\mathbf r}\cdot\hat{\mathbf J} = -k/|\mathbf J| \neq 0$.

So the particle cannot orbit the monopole on a circle centered there. Its motion lies on a cone with apex at the monopole, and the cone's half-angle is fixed by $k/|\mathbf J|$. This is the same conclusion as before: the trajectory is not planar when $q\,q_m\neq 0$.

---

**User:** Using the Dirac quantization condition with $n=1$ and elementary charge $e \approx 1.602 \times 10^{-19}\ \text{C}$, what is the numerical value of the minimum magnetic charge $q_m$ expressed strictly in $\text{A}\cdot\text{m}$? Give the result in scientific notation to three significant figures.

**Assistant:** **≈ 3.29 × 10⁻⁹ A·m**

The Dirac condition in SI, with the magnetic charge expressed as $g = \mu_0 q_m$ in webers, is $e\,g = n h$. Setting $n = 1$ and $g = \mu_0 q_m$ gives

$$q_m = \frac{h}{\mu_0\, e}.$$

Using $h = 6.62607\times10^{-34}\ \text{J·s}$, $\mu_0 = 1.25664\times10^{-6}\ \text{H/m}$, and $e = 1.602\times10^{-19}\ \text{C}$:

$$\mu_0 e \approx 2.0133\times10^{-25}\ \text{T·m·C/A}\cdot\text{(SI product)}, \qquad q_m = \frac{6.62607\times10^{-34}}{2.0133\times10^{-25}} \approx 3.29\times10^{-9}\ \text{A·m}.$$

---

**User:** Suppose two identical magnetic monopoles with the minimum Dirac charge $q_m$ (in $\text{A}\cdot\text{m}$) are separated by a distance $r$, and compare them with two electrons separated by the same distance $r$ in vacuum. What is the approximate numerical value of the ratio $F_{mm}/F_{ee}$ in terms of the fine-structure constant $\alpha$? Start with the exact expression in $\alpha$ and its approximate numerical value.

**Assistant:** **Exact result:** $\dfrac{F_{mm}}{F_{ee}} = \dfrac{1}{4\alpha^{2}}\approx 4.69\times10^{3}$

**Forces.** In SI, with $q_m$ in A·m, the force between two monopoles is $F_{mm} = \dfrac{\mu_0 q_m^2}{4\pi r^2}$. The Coulomb force between two electrons is $F_{ee} = \dfrac{e^2}{4\pi\varepsilon_0 r^2}$. The ratio is

$$\frac{F_{mm}}{F_{ee}} = \frac{\mu_0\varepsilon_0\,q_m^2}{e^2} = \frac{q_m^2}{c^2 e^2},$$

using $\mu_0\varepsilon_0 = 1/c^2$.

**Substitute the Dirac charge.** From the earlier result, $q_m = \dfrac{h}{\mu_0 e}$, so

$$\frac{F_{mm}}{F_{ee}} = \frac{1}{c^2}\left(\frac{h}{\mu_0 e^2}\right)^2.$$

**Express in $\alpha$.** The fine-structure constant satisfies $\alpha = \dfrac{\mu_0 c\, e^2}{2h}$, so $\dfrac{h}{\mu_0 e^2} = \dfrac{c}{2\alpha}$. Therefore

$$\frac{F_{mm}}{F_{ee}} = \frac{1}{c^2}\cdot\frac{c^2}{4\alpha^2} = \frac{1}{4\alpha^2}.$$

**Numerical value.** With $\alpha \approx 7.2974\times10^{-3}$, $4\alpha^2 \approx 2.130\times10^{-4}$, so the ratio is about $4.69\times10^{3}$.

This is the Gaussian result $g^2/e^2$ for the minimal Dirac charge $g = e/2\alpha$, so the two conventions agree.

---

**User:** Given a fixed magnetic monopole at the origin, non-relativistic mechanics ($v \ll c$), negligible radiation reaction, and $\mathbf{L}_{\text{field}} = -k\,\hat{\mathbf{r}}$ with $k = \frac{\mu_0 q q_m}{4\pi}$ (in SI units, $q_m$ in $\text{A}\cdot\text{m}$), is $\mathbf{L}_{\text{field}}$ constant in time for a moving charge with $\mathbf{v} \neq \mathbf{0}$ and $\frac{d\hat{\mathbf{r}}}{dt} \neq \mathbf{0}$? Start with Yes or No, then briefly justify.

**Assistant:** **No.** $\mathbf{L}_{\text{field}} = -k\,\hat{\mathbf r}$ changes whenever the charge moves across directions, because $\hat{\mathbf r}$ is the only time-dependent factor. Its time derivative is

$$\frac{d\mathbf L_{\text{field}}}{dt} = -k\,\frac{d\hat{\mathbf r}}{dt} \neq 0,$$

since $k \neq 0$ and $d\hat{\mathbf r}/dt \neq 0$ by assumption.

This matches the earlier result. The mechanical angular momentum changes at the rate $+k\,d\hat{\mathbf r}/dt$, so the conserved quantity is the total $\mathbf L_{\text{mech}} + \mathbf L_{\text{field}} = \mathbf L_{\text{mech}} - k\,\hat{\mathbf r}$, not either part alone.

---

**User:** Suppose in SI units ($q_m$ in $\text{A}\cdot\text{m}$) a universe contains multiple charged particles, and every particle has the exact same ratio $q_m / q$ (with $q_m \neq 0$ and $q \neq 0$). Under a duality rotation of $(\mathbf{E}, c\mathbf{B})$ and $(q, q_m/c)$, can all magnetic charges be rotated away simultaneously so that the theory reduces to standard electromagnetism without changing physical predictions? Start with Yes or No, then give a brief justification.

**Assistant:** **Yes.** Because every particle has the same ratio $q_m/q$, all the charge pairs $(q_i,\ q_{m,i}/c)$ point in the same direction in the $(q,\,q_m/c)$ plane. A single duality rotation by the angle $\theta$ with $\tan\theta = (q_m/c)/q$ therefore maps every pair to $(\pm|\cdot|,\ 0)$, so all magnetic charges vanish at once. The rotation acts on $(\mathbf E, c\mathbf B)$ and on the source densities with the same angle, so Maxwell's equations and the Lorentz force keep their form, and the physical predictions are unchanged. The magnetic charges are removed only because the ratio is common; for particles with differing ratios, no single rotation would eliminate all of them.

---

**User:** Using the Dirac quantization condition in SI units ($q_m$ in $\text{A}\cdot\text{m}$), suppose the smallest electric charge magnitude present is $\vert{}e\vert{}/3$ instead of $\vert{}e\vert{}$, with no color magnetic charge involved. By what numerical factor does the minimum allowed magnetic charge $q_{m,\min}$ increase compared to the $n=1$ value obtained with electric charge magnitude $\vert{}e\vert{}$? Start with a single number, then briefly explain.

**Assistant:** **3**

The Dirac condition gives $q_m = \dfrac{nh}{\mu_0 q}$ for electric charge $q$. The minimum magnetic charge is inversely proportional to the electric charge, so reducing the smallest electric charge from $|e|$ to $|e|/3$ multiplies $q_{m,\min}$ by 3.

---

**User:** Does the standard charge–monopole calculation of $\mathbf{L}_{\text{field}}$ and Dirac quantization by itself justify weak-coupling perturbation theory for magnetic charges and provide a complete, manifestly local and covariant quantum field theory without subtleties? Start with Yes or No, then give a brief justification.

**Assistant:** **No.** Dirac quantization makes the magnetic coupling strong, not weak. With the minimal charge, $e\,g = \hbar c/2$ in Gaussian units, so $g/e = 1/(2\alpha) \approx 69$, and the coupling $\alpha_m = g^2/\hbar c \approx 1/(4\alpha)$ is large. A perturbative expansion in magnetic charge therefore does not converge, and the classical $\mathbf L_{\text{field}}$ calculation cannot justify it.

The standard description also has subtleties. The gauge potential for a monopole cannot be globally defined without a Dirac string or a nontrivial fiber bundle, so the formulation is not manifestly local in the usual gauge-field sense. Monopole self-energies and renormalization need separate treatment. A fully local, covariant quantum theory of magnetic charges requires additional structure, such as the 't Hooft–Polyakov construction in a non-Abelian gauge theory, which is not provided by the classical calculation alone.

---

**User:** trancript this whole conversation as Haiku .md
