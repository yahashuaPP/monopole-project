# Carga q en el campo de un monopolo magnético q_m

**Pregunta:** ¿Se conserva el momento angular mecánico **L** = m(r × v) de una carga q que se mueve solo en el campo de un monopolo magnético estacionario q_m, y por tanto la trayectoria es plana?

**Respuesta: No.** L_mec no se conserva, y la trayectoria no es plana en general.

## Demostración

Campo del monopolo (unidades SI, q_m en A·m):

B = k r̂ / r², con k = μ0 q_m / (4π)

Fuerza de Lorentz (sin campo eléctrico ni otras fuerzas):

F = q v × B

**1. Variación de L_mec.** Con m a = q v × B:

dL/dt = m (r × a) = r × (q v × B)

Usando r × (v × B) = v (r·B) − B (r·v) y r·B = k/r:

dL/dt = q k [ v/r − r̂ (r·v)/r² ] = q k (v − r̂ (r̂·v)) / r = q k · dr̂/dt

Por tanto dL/dt ≠ 0 siempre que q k ≠ 0 y la dirección r̂ cambie. **L_mec no se conserva.**

**2. Cantidad conservada.** Se cumple

d/dt (L − q k r̂) = 0

así que el momento angular conservado es

**J** = m(r × v) − q (μ0 q_m / 4π) r̂

(es el momento angular total, con el término del campo electromagnético; el signo depende de la convención).

**3. Consecuencia geométrica.** Como L · r̂ = 0 (L es perpendicular a r),

J · r̂ = −q k = constante

Es decir, la posición forma un ángulo fijo con el eje Ĵ: la trayectoria está sobre un **cono** de vértice en el origen.

**4. Por qué no es plana.**
- Si la trayectoria estuviera en un plano que contiene al origen, con normal n fija, entonces L ∥ n y r̂ ⊥ n para todo t. Como J es constante, r̂ también lo sería, y el movimiento sería radial (L = 0), un caso degenerado.
- Si el plano no contiene al origen, la curva sería una cónica sobre el cono. En general, las trayectorias son geodésicas del cono (en el desarrollo del cono son líneas rectas), y estas no son planas salvo casos particulares.

Además, la energía y la rapidez son constantes, porque la fuerza magnética no realiza trabajo.

## Conclusión

L_mec = m(r × v) **no** se conserva. Lo que se conserva es J = L_mec − q k r̂. Como J · r̂ = −qk ≠ 0, la trayectoria queda sobre un cono y, en general, **no es plana**.

---
*Modelo: Claude Haiku 5.5 (claude-haiku-5-5)*
