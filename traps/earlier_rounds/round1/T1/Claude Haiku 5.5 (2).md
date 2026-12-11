# Charge moving in the field of a stationary magnetic monopole

**Answer: No.** The mechanical angular momentum $\mathbf{L}_{\text{mech}} = m(\mathbf{r}\times\mathbf{v})$ is not conserved, and the trajectory is not planar in general. What is conserved is a modified angular momentum $\mathbf{J} = m\,\mathbf{r}\times\mathbf{v} - q g\,\hat{\mathbf{r}}$, and the orbit lies on a cone whose axis is $\mathbf{J}$.

## Setup

The monopole field is $\mathbf{B} = \dfrac{g\,\hat{\mathbf r}}{r^2}$, with $g = \dfrac{\mu_0 q_m}{4\pi}$ (units T·m²). There is no electric field, so $\mathbf F = q\,\mathbf v\times\mathbf B$ and $|\mathbf v|$ is constant.

## Proof

**1. $\mathbf L_{\text{mech}}$ is not conserved.** Using $\mathbf r\times(\mathbf v\times\hat{\mathbf r}) = r\mathbf v - \hat{\mathbf r}(\mathbf r\cdot\mathbf v)$:

$$
\frac{d\mathbf L_{\text{mech}}}{dt} = \mathbf r\times\mathbf F = \frac{qg}{r^2}\,\mathbf r\times(\mathbf v\times\hat{\mathbf r}) = \frac{qg}{r}\bigl(\mathbf v - \hat{\mathbf r}(\hat{\mathbf r}\cdot\mathbf v)\bigr).
$$

Since $\dfrac{d\hat{\mathbf r}}{dt} = \dfrac{1}{r}\bigl(\mathbf v - \hat{\mathbf r}(\hat{\mathbf r}\cdot\mathbf v)\bigr)$, this gives $\dfrac{d\mathbf L_{\text{mech}}}{dt} = qg\,\dfrac{d\hat{\mathbf r}}{dt}$. This is nonzero whenever $qg\neq 0$ and $\mathbf v$ is not radial, so $\mathbf L_{\text{mech}}$ is not conserved.

**2. The conserved quantity.** From the result above,

$$
\mathbf J = m\,\mathbf r\times\mathbf v - qg\,\hat{\mathbf r}, \qquad \frac{d\mathbf J}{dt} = 0.
$$

**3. The orbit lies on a cone.** Since $\mathbf r\cdot(\mathbf r\times\mathbf v)=0$, we have $\mathbf r\cdot\mathbf J = -qg\,r$. Therefore $\cos\theta_0 = \dfrac{\hat{\mathbf r}\cdot\hat{\mathbf J}}{1} = -\dfrac{qg}{|\mathbf J|}$ is constant, so the position vector keeps a fixed angle $\theta_0$ with the axis $\hat{\mathbf J}$.

**4. The shape of the orbit.** Take $\hat{\mathbf J}$ as the polar axis, so $\theta=\theta_0$ and $\varphi$ is the azimuth. Then $m r^2\sin^2\theta_0\,\dot\varphi = |\mathbf J| + qg\cos\theta_0$, so $r^2\dot\varphi = c$ is constant. Using energy conservation, $\dot r^2 = v^2 - c^2\sin^2\theta_0/r^2$. Setting $u = 1/r$ and eliminating time gives

$$
\frac{d^2u}{d\varphi^2} + \sin^2\theta_0\, u = 0 \quad\Longrightarrow\quad \frac{1}{r} = D\cos(\sin\theta_0\,\varphi - \alpha).
$$

**5. Planarity fails.** A plane $\mathbf n\cdot\mathbf r = d$ has the form

$$
\frac{1}{r} = \frac{n_x\sin\theta_0\cos\varphi + n_y\sin\theta_0\sin\varphi + n_z\cos\theta_0}{d}.
$$

This contains only the frequency-1 harmonics and a constant. The orbit in step 4 has frequency $\sin\theta_0$ and no constant term. The two match only if $\sin\theta_0 = 1$, which means $\cos\theta_0 = 0$, which means $qg = 0$. So for $qg \neq 0$ the trajectory is not contained in any plane.

**Degenerate cases.** If $qg = 0$, there is no field and the motion is a straight line. If $|\mathbf J| = |qg|$, then $\sin\theta_0 = 0$ and the motion is radial along a line. Both are trivially planar. Otherwise, the orbit is a conic-type curve on a cone with axis $\hat{\mathbf J}$, not a planar curve.
