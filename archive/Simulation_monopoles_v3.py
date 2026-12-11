"""
Monopole simulations (ps9), v3
==============================

Part A  charge in a monopole field.  Units m = r0 = v0 = 1, so
            dv/dt = kappa (v x r) / r^3,    kappa = mu0 q g / (4 pi m r0 v0)
        Conserved: |v| and J = L - kappa r_hat   (L = m r x v is NOT conserved).
        Initial state: r0 = (1,0,0), v0 = (cos th0, sin th0, 0).
        Then J(0) = (-kappa, 0, sin th0), so
            |J| = sqrt(kappa^2 + sin^2 th0),      tan(alpha) = sin(th0) / kappa
        and the trajectory lies on a cone of half-angle alpha around u = -J/|J|.
        Unrolling that cone onto a plane turns the path into a straight line
        r(t) = (1 + t cos th0, t sin th0), which gives an exact solution to compare with.

Part B  angular momentum of the field of a static charge (at z = d) and a monopole
        (at the origin).  L_field = eps0 * Integral r x (E x B) dV with 4 pi eps0 = 1.
        Axial symmetry reduces it to a 2D integral over (rho, z).  Expected result
        L_z = -kappa_B * sign(d), with kappa_B = mu0 q g / (4 pi) = 1 in these units.
        This matches Part A: J = L - kappa r_hat means L_field = -kappa r_hat,
        and r_hat points from the monopole to the charge (+z for d > 0).

How the integral in Part B is made finite and well behaved
----------------------------------------------------------
* Singularities: the integrand blows up at the monopole (rho = 0, z = 0) and at the
  charge (rho = 0, z = d), like 1/R^2 times the measure rho drho dz, so it is
  integrable.  dblquad never evaluates the endpoints of its intervals, so the z range
  is split at z = 0 and z = d and both singular points end up on interval edges.
  Measured here (checked in part_B): the split does not change the value (differences
  of about 1e-11) but needs 3 to 5 times fewer integrand evaluations, so it is a cost
  saving, not a correctness fix.
  The midpoint grid never lands on the singular points either (cell centres are half
  a cell away from them).
* Infinite domain: the integral is truncated to rho < Lam, |z| < Lam.  The tail left
  out falls off like 1/Lam, so L(Lam) = L_exact + C/Lam + ...  Combining Lam and 2 Lam,
  2 L(2 Lam) - L(Lam), cancels C (Richardson extrapolation).
* Convergence studies: cutoff Lam, grid spacing h, and the separation d.

Every result is followed by a check.  The PASS/FAIL table at the end collects them,
and the script exits with an error if any check fails.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp, dblquad
import matplotlib.pyplot as plt
from matplotlib.colors import SymLogNorm

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

N = 91                                  # last two digits of the student ID (TODO: confirm)
KAPPA = 0.5 + N/100
THETA = np.radians(30 + N/2)
T_END = 40.0
KAPPA_B = 1.0                           # mu0 q g / (4 pi) in the units of Part B
print(f"N = {N}:  kappa = {KAPPA:.2f},  theta0 = {np.degrees(THETA):.1f} deg")

RESULTS = []                            # (name, passed, detail) for the final table


def record(name, passed, detail):
    RESULTS.append((name, bool(passed), detail))


def loglog_slope(x, y):
    return np.polyfit(np.log10(x), np.log10(y), 1)[0]


# =============================================================================
# Part A
# =============================================================================
def rhs(t, s, k):
    r, v = s[:3], s[3:]
    return np.concatenate([v, k*np.cross(v, r)/np.linalg.norm(r)**3])


def initial_state(th):
    return np.array([1.0, 0.0, 0.0, np.cos(th), np.sin(th), 0.0])


def solve(tol, k=KAPPA, th=THETA, t_end=T_END, n=3000):
    s = solve_ivp(rhs, [0, t_end], initial_state(th), args=(k,), method='DOP853',
                  rtol=tol, atol=tol, t_eval=np.linspace(0, t_end, n))
    if not s.success:
        raise RuntimeError(s.message)
    return s


def invariants(state, k):
    """Return L = r x v and J = L - k r_hat along the whole trajectory (m = 1)."""
    pos, vel = state[:3].T, state[3:].T
    L = np.cross(pos, vel)
    J = L - k*pos/np.linalg.norm(pos, axis=1)[:, None]
    return L, J


def cone_frame(k, th):
    """Axis u, half-angle alpha and an orthonormal basis (e1, e2) around the axis.
    All of it follows from J(0) = (-k, 0, sin th), no numerical solution needed."""
    J0 = np.array([-k, 0.0, np.sin(th)])
    JJ = np.linalg.norm(J0)
    u = -J0/JJ
    alpha = np.arccos(k/JJ)
    r0 = np.array([1.0, 0.0, 0.0])
    v0 = np.array([np.cos(th), np.sin(th), 0.0])
    e1 = r0 - (r0 @ u)*u                # direction of r0 perpendicular to the axis
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    sgn = np.sign(v0 @ e2)              # sense in which the path goes around the axis
    return u, alpha, e1, e2, sgn, JJ


def exact_trajectory(t, k, th):
    """Exact path: a straight line on the unrolled cone, wrapped back onto the cone."""
    u, alpha, e1, e2, sgn, _ = cone_frame(k, th)
    r = np.sqrt(1 + 2*t*np.cos(th) + t*t)                    # length of the line's position
    psi = np.arctan2(t*np.sin(th), 1 + t*np.cos(th))         # its polar angle in the plane
    phi = sgn*psi/np.sin(alpha)                              # the cone's circle at slant s has
                                                             # circumference 2 pi s sin(alpha)
    return r[:, None]*(np.cos(alpha)*u
                       + np.sin(alpha)*(np.cos(phi)[:, None]*e1 + np.sin(phi)[:, None]*e2))


def part_A():
    print("\n=== Part A ===")
    t = np.linspace(0, T_END, 3000)
    sol = solve(1e-12)
    pos = sol.y[:3].T
    R = np.linalg.norm(pos, axis=1)
    L, J = invariants(sol.y, KAPPA)
    u, alpha, e1, e2, sgn, J_an = cone_frame(KAPPA, THETA)

    # ---- J and cone angle: numbers against closed forms --------------------------
    JJ = np.linalg.norm(J[0])
    print("J numeric =", JJ, " analytic sqrt(k^2+sin^2 th) =", J_an)
    record("A: |J(0)| = sqrt(kappa^2 + sin^2 theta0)", abs(JJ - J_an) < 1e-12, f"diff = {abs(JJ - J_an):.1e}")

    ang = np.degrees(np.arccos(np.clip(pos @ u/R, -1, 1)))
    alpha_deg = np.degrees(np.arctan2(np.sin(THETA), KAPPA))
    print("alpha (deg) =", np.degrees(alpha), " tan(alpha) = sin(th)/kappa gives", alpha_deg)
    print("angle between r and axis: min", ang.min(), " max", ang.max())
    record("A: angle(r, axis) stays constant", np.ptp(ang) < 1e-8, f"spread = {np.ptp(ang):.1e} deg")
    record("A: that angle equals arctan(sin theta0 / kappa)", abs(ang.mean() - alpha_deg) < 1e-8,
           f"diff = {abs(ang.mean() - alpha_deg):.1e} deg")

    # ---- exact trajectory ----------------------------------------------------------
    ex = exact_trajectory(t, KAPPA, THETA)
    err_pos = np.max(np.linalg.norm(pos - ex, axis=1))
    print("max |r_numeric - r_exact| at tol 1e-12 =", err_pos)
    record("A: trajectory equals the exact solution (tol 1e-12)", err_pos < 1e-9, f"max error = {err_pos:.1e}")

    # ---- figure A1: trajectory with the predicted cone (own construction) ------------
    near = sol.t <= 8                                  # the bend is near the monopole
    s_, p_ = np.meshgrid(np.linspace(0, R[near].max(), 15), np.linspace(0, 2*np.pi, 40))
    cone = s_[..., None]*(np.cos(alpha)*u
                          + np.sin(alpha)*(np.cos(p_)[..., None]*e1 + np.sin(p_)[..., None]*e2))
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(*pos[near].T, label='trajectory (t = 0 to 8)')
    ax.plot_surface(cone[..., 0], cone[..., 1], cone[..., 2], alpha=0.2, color='C1')
    ax.plot([0], [0], [0], 'r*', ms=12, label='monopole')
    ax.set_aspect('equal')
    ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_zlabel('z')
    ax.set_title(f'Trajectory and predicted cone (half-angle {np.degrees(alpha):.2f} deg)')
    ax.legend()
    fig.savefig(OUT/'figA1_trajectory_cone.png', dpi=150)
    plt.close(fig)

    # ---- figure A2: unrolled cone -> straight line --------------------------------
    phi = np.unwrap(np.arctan2(pos @ e2, pos @ e1))
    psi_num = sgn*phi*np.sin(alpha)
    xu, yu = R*np.cos(psi_num), R*np.sin(psi_num)
    xl, yl = 1 + t*np.cos(THETA), t*np.sin(THETA)
    err_unroll = np.max(np.hypot(xu - xl, yu - yl))
    record("A: unrolled cone gives a straight line", err_unroll < 1e-8, f"max distance = {err_unroll:.1e}")
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(xl, yl, 'k-', lw=1, label='straight line (exact)')
    ax.plot(xu[::100], yu[::100], 'o', ms=4, label='numerical solution')
    ax.plot([0], [0], 'r*', ms=12, label='monopole (cone apex)')
    ax.set_aspect('equal')
    ax.set_xlabel('r cos(psi)'); ax.set_ylabel('r sin(psi)')
    ax.set_title('Cone unrolled onto a plane (psi = azimuth x sin alpha)')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12))       # outside, so it hides nothing
    fig.savefig(OUT/'figA2_unrolled_cone.png', dpi=150, bbox_inches='tight')
    plt.close(fig)

    # ---- tolerance study ---------------------------------------------------------
    tols = 10.0**-np.arange(3, 13)
    ev, ej, el, ep = [], [], [], []
    print("\n tol        |v|-1      J error    dL/L0      |r-r_exact|")
    for tol in tols:
        s = solve(tol)
        p = s.y[:3].T
        speed = np.linalg.norm(s.y[3:], axis=0)
        L_, J_ = invariants(s.y, KAPPA)
        ev.append(np.max(np.abs(speed - 1)))
        ej.append(np.max(np.linalg.norm(J_ - J_[0], axis=1))/np.linalg.norm(J_[0]))
        el.append(np.max(np.linalg.norm(L_ - L_[0], axis=1))/np.linalg.norm(L_[0]))
        ep.append(np.max(np.linalg.norm(p - ex, axis=1)))
        print(f" {tol:7.0e}  {ev[-1]:.2e}  {ej[-1]:.2e}  {el[-1]:.2e}  {ep[-1]:.2e}")
    slopes = {name: loglog_slope(tols, e) for name, e in [('speed', ev), ('J', ej), ('trajectory', ep)]}
    print("error ~ tol^s with s =", {k: round(v, 2) for k, v in slopes.items()})
    record("A: |v| conserved to integrator precision (tol 1e-12)", ev[-1] < 1e-10, f"max | |v| - 1 | = {ev[-1]:.1e}")
    record("A: J conserved to integrator precision (tol 1e-12)", ej[-1] < 1e-10, f"relative change = {ej[-1]:.1e}")
    record("A: L is NOT conserved", min(el) > 0.1, f"relative change = {min(el):.2f} at every tolerance")
    record("A: errors shrink with the tolerance (slope 0.5 to 1.5)",
           all(0.5 < s_ < 1.5 for s_ in slopes.values()),
           ", ".join(f"{k} {v:.2f}" for k, v in slopes.items()))

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.loglog(tols, ev, 'o-', label='|v| error')
    ax.loglog(tols, ej, 'o-', label='J error (relative)')
    ax.loglog(tols, ep, 'o-', label='position error vs exact solution')
    ax.loglog(tols, el, 's--', label='change in L (real physics, not error)')
    ax.loglog(tols, tols, 'k:', label='error = tol')
    ax.set_xlabel('solver tolerance (rtol = atol)')
    ax.set_ylabel('maximum deviation over t = 0 to 40')
    ax.set_title('Conservation and accuracy against the tolerance')
    ax.legend()
    fig.savefig(OUT/'figA3_tolerance.png', dpi=150)
    plt.close(fig)

    # ---- limiting cases ----------------------------------------------------------
    s0 = solve(1e-12, k=0.0)                                   # no monopole: straight line
    line = np.stack([1 + t*np.cos(THETA), t*np.sin(THETA), 0*t], axis=1)
    err0 = np.max(np.linalg.norm(s0.y[:3].T - line, axis=1))
    print("\nkappa = 0: max distance to the straight line =", err0)
    record("A: kappa -> 0 gives a straight line", err0 < 1e-9, f"max error = {err0:.1e}")

    kappas = np.logspace(-2, 1.5, 12)
    a_num, a_an = [], []
    for k in kappas:
        s = solve(1e-10, k=k)
        p = s.y[:3].T
        _, J_ = invariants(s.y, k)
        ua = -J_[0]/np.linalg.norm(J_[0])
        a_num.append(np.degrees(np.mean(np.arccos(np.clip(p @ ua/np.linalg.norm(p, axis=1), -1, 1)))))
        a_an.append(np.degrees(np.arctan2(np.sin(THETA), k)))
    a_num, a_an = np.array(a_num), np.array(a_an)
    err_a = np.max(np.abs(a_num - a_an))
    print("max |alpha_numeric - alpha_analytic| over the kappa sweep (deg) =", err_a)
    record("A: cone angle vs kappa matches arctan(sin theta0 / kappa)", err_a < 1e-6, f"max diff = {err_a:.1e} deg")
    fig, ax = plt.subplots(figsize=(7, 5))
    kk = np.logspace(-2, 1.5, 200)
    ax.semilogx(kk, np.degrees(np.arctan2(np.sin(THETA), kk)), 'k-', label='arctan(sin theta0 / kappa)')
    ax.semilogx(kappas, a_num, 'o', label='measured from the simulation')
    ax.axvline(KAPPA, color='gray', ls=':', label=f'this project (kappa = {KAPPA:.2f})')
    ax.axhline(90, color='C3', ls='--', lw=0.8)
    ax.set_xlabel('kappa'); ax.set_ylabel('cone half-angle alpha (deg)')
    ax.set_title('Limits: alpha -> 90 deg (a plane) as kappa -> 0, alpha -> 0 as kappa grows')
    ax.legend()
    fig.savefig(OUT/'figA4_cone_angle_vs_kappa.png', dpi=150)
    plt.close(fig)


# =============================================================================
# Part B
# =============================================================================
def g(rho, z, d):
    """Integrand of L_z over (rho, z), already multiplied by 2 pi rho (phi integrated out).
    z-component of r x (E x B) = E_z / r - (z / r) (r_hat . E) / r, because r . B = 1/r,
    with E = (r - d z_hat)/|r - d z_hat|^3 and B = r/r^3."""
    R3 = (rho**2 + (z - d)**2)**1.5
    Er = rho/R3
    Ez = (z - d)/R3
    r = np.sqrt(rho**2 + z**2)
    rE = (rho*Er + z*Ez)/r
    return 2*np.pi*rho*(Ez - z/r*rE)/r


def ring_field_momentum(rho, z, d, nphi=64):
    """Full Cartesian vector r x (E x B) at nphi points of a ring (rho, z)."""
    ph = np.linspace(0, 2*np.pi, nphi, endpoint=False)
    pts = np.stack([rho*np.cos(ph), rho*np.sin(ph), np.full_like(ph, z)], axis=1)
    sep = pts - np.array([0.0, 0.0, d])
    E = sep/np.linalg.norm(sep, axis=1)[:, None]**3
    B = pts/np.linalg.norm(pts, axis=1)[:, None]**3
    return np.cross(pts, np.cross(E, B))


def LzB(d, Lam, eps=1e-9, split=True, counter=None):
    """L_z over the box rho < Lam, |z| < Lam.  With split=True the z range is cut at
    z = 0 and z = d.  counter (a one-element list) accumulates the number of integrand calls."""
    pts = sorted({-Lam, 0.0, d, Lam}) if split else [-Lam, Lam]

    def f(rho, z):
        if counter is not None:
            counter[0] += 1
        return g(rho, z, d)

    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        tot += dblquad(f, a, b, 0, Lam, epsabs=eps, epsrel=eps)[0]
    return tot/(4*np.pi)


def LzB_extrap(d, Lam):
    """The cutoff error goes like 1/Lam, so 2 L(2 Lam) - L(Lam) cancels it."""
    return 2*LzB(d, 2*Lam) - LzB(d, Lam)


def grid(d, Lam, h):
    """Midpoint rule on a regular (rho, z) grid; cell centres never touch a singularity."""
    nr, nz = int(Lam/h), int(2*Lam/h)
    rho = (np.arange(nr) + 0.5)*h
    tot = 0.0
    for i in range(nz):
        z = -Lam + (i + 0.5)*h
        tot += g(rho, z, d).sum()*h*h
    return tot/(4*np.pi)


def part_B():
    print("\n=== Part B ===")

    # ---- only L_z survives -------------------------------------------------------
    rng = np.random.default_rng(0)
    worst_perp, worst_z, typical = 0.0, 0.0, 0.0
    for _ in range(5):
        rho, z = rng.uniform(0.1, 3.1), rng.uniform(-3, 3)
        f = ring_field_momentum(rho, z, 1.0)
        I = f.sum(axis=0)*2*np.pi/len(f)
        scale = np.max(np.abs(f[:, :2]))
        typical = max(typical, scale)
        worst_perp = max(worst_perp, np.max(np.abs(I[:2]))/scale)
        worst_z = max(worst_z, abs(I[2] - g(rho, z, 1.0)/rho)/abs(I[2]))
    print(f"ring test: |Ix|,|Iy| relative to the pointwise x,y values <= {worst_perp:.1e}"
          f" (pointwise values reach {typical:.2e}); z part vs g: {worst_z:.1e}")
    record("B: x and y components cancel around every ring", worst_perp < 1e-12, f"worst ratio = {worst_perp:.1e}")
    record("B: z component of the vector matches the integrand g", worst_z < 1e-10, f"worst relative diff = {worst_z:.1e}")

    # ---- does splitting the z range at the singular points matter? ---------------------
    n_split, n_whole = [0], [0]
    v_split = LzB(1.0, 20, counter=n_split)
    v_whole = LzB(1.0, 20, split=False, counter=n_whole)
    print(f"split at z = 0, d: {n_split[0]} integrand calls; no split: {n_whole[0]} calls;"
          f" values differ by {abs(v_split - v_whole):.1e}")
    record("B: splitting at the singular z values leaves the result unchanged",
           abs(v_split - v_whole) < 1e-8,
           f"diff = {abs(v_split - v_whole):.1e}, {n_whole[0]/n_split[0]:.1f}x fewer calls with the split")

    # ---- cutoff study (d = 1) ----------------------------------------------------
    cc = [5, 10, 20, 40, 80]
    Lc = {c: LzB(1.0, c) for c in cc}
    raw = np.array([abs(Lc[c] + KAPPA_B) for c in cc])
    ext = np.array([abs(2*Lc[2*c] - Lc[c] + KAPPA_B) for c in cc[:-1]])
    s_raw, s_ext = loglog_slope(cc, raw), loglog_slope(cc[:-1], ext)
    for c, a in zip(cc, raw):
        print("cutoff", c, "error", a)
    print("extrapolated errors:", ext)
    print(f"slopes: raw {s_raw:.2f}, extrapolated {s_ext:.2f}")
    record("B: cutoff error goes like 1/Lam", -1.1 < s_raw < -0.9, f"slope = {s_raw:.2f}")
    record("B: extrapolation improves the cutoff order", s_ext < -2, f"slope = {s_ext:.2f}")

    # ---- L_z against Part A: -kappa r_hat ---------------------------------------
    Lz_pos = 2*Lc[80] - Lc[40]
    Lz_neg = LzB_extrap(-1.0, 40)
    print(f"\nd = +1: L_z = {Lz_pos:.8f}   expected -kappa_B = {-KAPPA_B}")
    print(f"d = -1: L_z = {Lz_neg:.8f}   expected +kappa_B = {+KAPPA_B}  (charge below the monopole, r_hat = -z)")
    record("B: L_z = -kappa_B (equals -kappa r_hat_z of Part A's J)", abs(Lz_pos + KAPPA_B) < 1e-5,
           f"L_z = {Lz_pos:.7f}")
    record("B: L_z changes sign when the charge is below the monopole", abs(Lz_neg - KAPPA_B) < 1e-5,
           f"L_z = {Lz_neg:.7f}")

    # ---- several separations -----------------------------------------------------
    dd = [0.25, 0.5, 1, 2, 4, 8]
    LAM0 = 200.0
    e_raw, e_fix, e_rel = [], [], []
    print("\n d      fixed Lam=40      fixed Lam=200      Lam=40 d")
    print("        (no extrap.)      (extrapolated)     (extrapolated)")
    for d in dd:
        e_raw.append(abs(LzB(d, 40.0) + KAPPA_B))
        e_fix.append(abs(LzB_extrap(d, LAM0) + KAPPA_B))
        e_rel.append(abs(LzB_extrap(d, 40*d) + KAPPA_B))
        print(f" {d:<6} {e_raw[-1]:.3e}        {e_fix[-1]:.3e}         {e_rel[-1]:.3e}")
    s_d = loglog_slope(dd, e_fix)
    print(f"fixed-cutoff residual grows like d^{s_d:.2f}: it is the cutoff residual (d/Lam)^3, not physics")
    record("B: L_z is independent of d (fixed cutoff 200, extrapolated)", max(e_fix) < 1e-5,
           f"max |L_z + kappa_B| = {max(e_fix):.1e}")
    record("B: what remains of the d-dependence at fixed cutoff is the cutoff residual (d^3)",
           2.5 < s_d < 3.5, f"residual ~ d^{s_d:.2f}")
    record("B: L_z is independent of d (cutoff 40 d, extrapolated)", max(e_rel) < 1e-5,
           f"max |L_z + kappa_B| = {max(e_rel):.1e}")

    # ---- grid study --------------------------------------------------------------
    hh = [0.2, 0.1, 0.05, 0.025]
    ref = LzB(1.0, 20)
    GG = np.array([abs(grid(1.0, 20, h) - ref) for h in hh])
    s_grid = loglog_slope(hh, GG)
    for h, e in zip(hh, GG):
        print("h", h, "error vs dblquad", e)
    print(f"grid slope {s_grid:.2f}")
    record("B: midpoint grid converges to dblquad with order 2", 1.8 < s_grid < 2.2, f"slope = {s_grid:.2f}")

    # ---- figures -----------------------------------------------------------------
    rho = np.linspace(0.01, 4, 400)
    zz = np.linspace(-3.0123, 4.0123, 560)
    RR, ZZ = np.meshgrid(rho, zz)
    G = g(RR, ZZ, 1.0)
    gmax = np.percentile(np.abs(G), 99.5)
    fig, ax = plt.subplots(figsize=(6, 7))
    m = ax.pcolormesh(RR, ZZ, G, cmap='RdBu_r', shading='auto',
                      norm=SymLogNorm(linthresh=1e-2, vmin=-gmax, vmax=gmax))
    ax.plot([0], [0], 'k*', ms=12, label='monopole')
    ax.plot([0], [1], 'ko', ms=7, label='charge (d = 1)')
    fig.colorbar(m, label='g(rho, z)  (symlog scale)')
    ax.set_xlabel('rho'); ax.set_ylabel('z')
    ax.set_title('Integrand of L_z: singular at the monopole and the charge')
    ax.legend(loc='lower right')
    fig.savefig(OUT/'figB1_integrand.png', dpi=150)
    plt.close(fig)

    fig, axs = plt.subplots(1, 3, figsize=(15, 4.5))
    axs[0].loglog(dd, e_raw, 'o-', label='fixed cutoff 40, no extrapolation')
    axs[0].loglog(dd, e_fix, 's-', label=f'fixed cutoff 200, extrapolated (residual ~ d^{s_d:.1f})')
    axs[0].loglog(dd, e_rel, '^-', label='cutoff 40 d, extrapolated')
    axs[0].set(xlabel='separation d', ylabel='|L_z + kappa_B|', title='Independence of d')
    axs[0].legend(fontsize=8)
    axs[1].loglog(cc, raw, 'o-', label=f'raw (slope {s_raw:.2f})')
    axs[1].loglog(cc[:-1], ext, 's-', label=f'extrapolated (slope {s_ext:.2f})')
    axs[1].set(xlabel='cutoff Lam (d = 1)', ylabel='|L_z + kappa_B|', title='Cutoff convergence')
    axs[1].legend(fontsize=8)
    axs[2].loglog(hh, GG, 'o-', label=f'midpoint grid (slope {s_grid:.2f})')
    axs[2].set(xlabel='grid spacing h', ylabel='|grid - dblquad|', title='Grid convergence')
    axs[2].legend(fontsize=8)
    for ax, ticks in zip(axs, [dd, cc, hh]):            # label only the values actually used
        ax.set_xticks(ticks, [str(x) for x in ticks])
        ax.xaxis.set_minor_formatter(plt.NullFormatter())
    fig.tight_layout()
    fig.savefig(OUT/'figB2_convergence.png', dpi=150)
    plt.close(fig)


# =============================================================================
def summary():
    print("\n=== Validation summary ===")
    w = max(len(n) for n, _, _ in RESULTS)
    for name, ok, detail in RESULTS:
        print(f"{'PASS' if ok else 'FAIL'}  {name:<{w}}  {detail}")
    n_ok = sum(ok for _, ok, _ in RESULTS)
    print(f"\n{n_ok}/{len(RESULTS)} checks passed")
    return n_ok == len(RESULTS)


if __name__ == "__main__":
    part_A()
    part_B()
    sys.exit(0 if summary() else 1)
