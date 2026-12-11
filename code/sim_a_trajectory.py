"""Simulation A: a charge moving in the field of a fixed magnetic monopole.

Equation of motion (SI):          m dv/dt = q v x B,   B = mu0 qm r_hat / (4 pi r^2)
Dimensionless (m = r0 = v0 = 1):  dv/dt = kappa (v x r) / r^3,
                                  kappa = mu0 q qm / (4 pi m r0 v0)

Initial conditions: r0 = (1, 0, 0), v0 = (cos th0, sin th0, 0), so th0 is the
angle between v0 and r0_hat.

Validation performed (all numbers go to results/sim_A.json):
  * conservation of |v| and of J = r x v - kappa r_hat, non-conservation of r x v
  * comparison with the EXACT solution, which we derive in the report:
      r(t)^2 = 1 + 2 cos(th0) t + t^2        (since r.a = 0 and |v| = 1)
      the path is a straight line on the unrolled cone (a geodesic), so the
      azimuth phi about the cone axis obeys
      sin(beta) [phi(t) - phi(0)] = atan((t + cos th0)/sin th0) - atan(cos th0/sin th0)
  * the cone: angle between r_hat and the axis stays equal to the predicted
    half-angle beta = arccos(|kappa|/|J|),  tan(beta) = |r x v| / |kappa|
  * limiting cases: kappa = 0 (free straight line) and v0 || r0 (radial line)
  * tolerance study for two integrators (DOP853 and RK45)
  * the sign check used in Part 3: the vector r x v + kappa r_hat (the sign
    that one LLM produced) is NOT conserved.

Run from the repository root:  python code/sim_a_trajectory.py
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(__file__))
from params import KAPPA, THETA0, THETA0_DEG, N, FIG_DIR, RES_DIR  # noqa: E402
from plotstyle import plt, C, MARKERS, INK, MUTED                   # noqa: E402

T_END = 40.0
N_OUT = 4001


# --------------------------------------------------------------------------- #
# Model
# --------------------------------------------------------------------------- #
def rhs(t, y, kappa):
    """dy/dt for y = (x, y, z, vx, vy, vz)."""
    r = y[:3]
    v = y[3:]
    a = kappa * np.cross(v, r) / np.linalg.norm(r) ** 3
    return np.concatenate([v, a])


def initial_state(theta0):
    return np.array([1.0, 0.0, 0.0, np.cos(theta0), np.sin(theta0), 0.0])


def solve(kappa=KAPPA, theta0=THETA0, tol=1e-12, t_span=(0.0, T_END),
          n_out=N_OUT, method="DOP853"):
    t_eval = np.linspace(t_span[0], t_span[1], n_out)
    sol = solve_ivp(rhs, t_span, initial_state(theta0), args=(kappa,),
                    method=method, rtol=tol, atol=tol, t_eval=t_eval)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def invariants(y, kappa):
    """Return speed, L_mech = r x v, and J = L_mech - kappa r_hat (arrays over time)."""
    pos = y[:3].T
    vel = y[3:].T
    rhat = pos / np.linalg.norm(pos, axis=1)[:, None]
    L = np.cross(pos, vel)
    J = L - kappa * rhat
    speed = np.linalg.norm(vel, axis=1)
    return speed, L, J, rhat


def cone_geometry(J0, kappa):
    """Cone axis u (unit vector the trajectory opens around) and half-angle beta.

    From J . r_hat = -kappa, r_hat makes the angle beta = arccos(|kappa|/|J|)
    with u = -sign(kappa) J/|J|.
    """
    Jn = np.linalg.norm(J0)
    u = -np.sign(kappa) * J0 / Jn
    beta = np.arccos(abs(kappa) / Jn)
    # orthonormal basis (a, b) of the plane perpendicular to u
    helper = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    a = np.cross(u, helper)
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    return u, beta, a, b


def exact_solution(t, kappa, theta0):
    """Exact position r(t) of the charge (vectorised over t).

    Built from: |r|(t) from r.a = 0, the cone from J, and the unrolled-cone
    straight line for the azimuth.  The direction of rotation about the axis
    is fixed by the sign of L_mech . u at t = 0.
    """
    y0 = initial_state(theta0)
    _, L, J, _ = invariants(y0[:, None], kappa)
    u, beta, a, b = cone_geometry(J[0], kappa)
    c, s = np.cos(theta0), np.sin(theta0)
    r = np.sqrt(1.0 + 2.0 * c * t + t ** 2)
    psi = np.arctan((t + c) / s) - np.arctan(c / s)          # unrolled angle
    # azimuth of r0 and sense of rotation
    r0 = y0[:3]
    phi0 = np.arctan2(r0 @ b, r0 @ a)
    v0 = y0[3:]
    # sense of rotation about u: sign of the azimuthal velocity at t = 0
    v_phi = v0 @ (np.cos(phi0) * b - np.sin(phi0) * a)
    sense = np.sign(v_phi)
    phi = phi0 + sense * psi / np.sin(beta)
    dirs = (np.cos(beta) * u[None, :]
            + np.sin(beta) * (np.cos(phi)[:, None] * a[None, :]
                              + np.sin(phi)[:, None] * b[None, :]))
    return r[:, None] * dirs


# --------------------------------------------------------------------------- #
# Checks
# --------------------------------------------------------------------------- #
def run_checks():
    res = {"N": N, "kappa": KAPPA, "theta0_deg": THETA0_DEG}
    sol = solve()
    t = sol.t
    speed, L, J, rhat = invariants(sol.y, KAPPA)
    J0 = J[0]
    Jn = np.linalg.norm(J0)
    u, beta, a, b = cone_geometry(J0, KAPPA)

    # analytic predictions
    L_pred = np.sin(THETA0)                       # |r0 x v0|
    J_pred = np.hypot(L_pred, KAPPA)
    beta_pred = np.arctan2(L_pred, abs(KAPPA))

    ang = np.arccos(np.clip(rhat @ u, -1, 1))
    pos = sol.y[:3].T
    r_num = np.linalg.norm(pos, axis=1)
    r_ex = np.sqrt(1 + 2 * np.cos(THETA0) * t + t ** 2)
    pos_ex = exact_solution(t, KAPPA, THETA0)

    res.update({
        "J_numeric": Jn,
        "J_predicted_sqrt(L^2+kappa^2)": J_pred,
        "beta_deg_numeric": float(np.degrees(beta)),
        "beta_deg_predicted": float(np.degrees(beta_pred)),
        "cone_angle_min_deg": float(np.degrees(ang.min())),
        "cone_angle_max_deg": float(np.degrees(ang.max())),
        "max_speed_error": float(np.max(abs(speed - 1))),
        "max_rel_J_error": float(np.max(np.linalg.norm(J - J0, axis=1)) / Jn),
        "max_rel_change_L_mech_vector": float(np.max(np.linalg.norm(L - L[0], axis=1)) / L_pred),
        "max_rel_change_|L_mech|": float(np.max(abs(np.linalg.norm(L, axis=1) - L_pred)) / L_pred),
        "max_radius_error_vs_exact": float(np.max(abs(r_num - r_ex))),
        "max_position_error_vs_exact": float(np.max(np.linalg.norm(pos - pos_ex, axis=1))),
    })

    # The sign trap: J_wrong = L + kappa r_hat (sign produced by one LLM)
    Jw = L + KAPPA * rhat
    res["max_rel_change_J_wrong_sign"] = float(
        np.max(np.linalg.norm(Jw - Jw[0], axis=1)) / np.linalg.norm(Jw[0]))

    # Limiting case 1: kappa = 0 -> straight line r0 + v0 t
    s0 = solve(kappa=0.0, t_span=(0, 10), n_out=501)
    y0 = initial_state(THETA0)
    line = y0[:3][:, None] + y0[3:][:, None] * s0.t[None, :]
    res["limit_kappa0_max_dev_from_line"] = float(np.max(abs(s0.y[:3] - line)))
    # Limiting case 2: v0 || r0 -> radial motion, no force
    s1 = solve(theta0=0.0, t_span=(0, 10), n_out=501)
    res["limit_radial_max_transverse_dev"] = float(np.max(abs(s1.y[1:3])))

    # Tolerance study
    tols = [10.0 ** -k for k in range(3, 14)]
    study = {}
    for method in ["DOP853", "RK45"]:
        rows = []
        for tol in tols:
            s = solve(tol=tol, method=method)
            sp, Ls, Js, _ = invariants(s.y, KAPPA)
            pe = exact_solution(s.t, KAPPA, THETA0)
            rows.append({
                "tol": tol,
                "speed": float(np.max(abs(sp - 1))),
                "J": float(np.max(np.linalg.norm(Js - Js[0], axis=1)) / np.linalg.norm(Js[0])),
                "pos": float(np.max(np.linalg.norm(s.y[:3].T - pe, axis=1))),
                "L": float(np.max(np.linalg.norm(Ls - Ls[0], axis=1)) / L_pred),
                "nfev": int(s.nfev),
            })
        study[method] = rows
    res["tolerance_study"] = study
    return res, sol, (u, beta, a, b)


# --------------------------------------------------------------------------- #
# Figures
# --------------------------------------------------------------------------- #
def fig_trajectory(u, beta, a, b, path):
    """3D trajectory (incoming part integrated backwards) on the predicted cone."""
    fwd = solve(t_span=(0, 8), n_out=800)
    bwd = solve(t_span=(0, -8), n_out=800)
    fig = plt.figure(figsize=(5.6, 5.0))
    ax = fig.add_subplot(111, projection="3d")
    rmax = max(np.linalg.norm(fwd.y[:3], axis=0).max(), np.linalg.norm(bwd.y[:3], axis=0).max())
    s, p = np.meshgrid(np.linspace(0, rmax, 20), np.linspace(0, 2 * np.pi, 60))
    gen = lambda k: s * (np.cos(beta) * u[k] + np.sin(beta) * (np.cos(p) * a[k] + np.sin(p) * b[k]))
    ax.plot_surface(gen(0), gen(1), gen(2), color=C[0], alpha=0.12, linewidth=0)
    ax.plot(*bwd.y[:3], color=C[1], ls="--", lw=1.4, label=r"$t\in[-8,0]$ (integrated backwards)")
    ax.plot(*fwd.y[:3], color=C[1], lw=1.8, label=r"$t\in[0,8]$")
    ax.plot(*fwd.y[:3, :1], "o", color=INK, ms=5, label=r"start $\mathbf{r}_0$")
    ax.plot([0], [0], [0], "*", color=C[4], ms=11, label="monopole")
    ax.plot([0, rmax * u[0]], [0, rmax * u[1]], [0, rmax * u[2]], color=MUTED, lw=1,
            label=r"cone axis $-\hat{\mathbf{J}}$")
    ax.set_xlabel("x / $r_0$"); ax.set_ylabel("y / $r_0$"); ax.set_zlabel("z / $r_0$")
    ax.set_aspect("equal")
    ax.set_title(rf"Trajectory on the predicted cone ($\kappa={KAPPA:.2f}$, "
                 rf"$\theta_0={THETA0_DEG:.1f}^\circ$, $\beta={np.degrees(beta):.2f}^\circ$)")
    ax.legend(loc="upper left", fontsize=7.5)
    fig.savefig(path)
    plt.close(fig)


def fig_conservation(sol, path):
    t = sol.t
    speed, L, J, _ = invariants(sol.y, KAPPA)
    L_pred = np.sin(THETA0)
    r_ex = np.sqrt(1 + 2 * np.cos(THETA0) * t + t ** 2)
    pos_ex = exact_solution(t, KAPPA, THETA0)
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
    ax = axs[0]
    floor = 1e-17
    ax.semilogy(t, np.maximum(abs(speed - 1), floor), color=C[0], label=r"$\,||\mathbf{v}|-1|$")
    ax.semilogy(t, np.maximum(np.linalg.norm(J - J[0], axis=1) / np.linalg.norm(J[0]), floor),
                color=C[1], label=r"$|\mathbf{J}(t)-\mathbf{J}(0)|/|\mathbf{J}|$")
    ax.semilogy(t, np.maximum(np.linalg.norm(sol.y[:3].T - pos_ex, axis=1), floor),
                color=C[2], label=r"$|\mathbf{r}-\mathbf{r}_{\rm exact}|$")
    ax.semilogy(t, np.maximum(abs(np.linalg.norm(L, axis=1) - L_pred) / L_pred, floor),
                color=C[4], lw=1.0, label=r"$\,||\mathbf{L}_{\rm mech}|-|\mathbf{L}_0||/|\mathbf{L}_0|$")
    ax.set_xlabel(r"$t\;(r_0/v_0)$"); ax.set_ylabel("deviation")
    ax.set_title("Conserved quantities and exact solution (DOP853, tol $10^{-12}$)")
    ax.set_ylim(1e-17, 1e-6)
    ax.legend(loc="upper left", ncol=2)
    ax = axs[1]
    ax.plot(t, np.linalg.norm(L - L[0], axis=1) / L_pred, color=C[3],
            label=r"$\mathbf{L}_{\rm mech}=m\,\mathbf{r}\times\mathbf{v}$")
    _, _, _, rh = invariants(sol.y, KAPPA)
    Jw = L + KAPPA * rh
    ax.plot(t, np.linalg.norm(Jw - Jw[0], axis=1) / np.linalg.norm(Jw[0]), color=C[5], ls="--",
            label=r"$\mathbf{L}_{\rm mech}+\kappa\hat{\mathbf{r}}$ (wrong sign, Part 3)")
    ax.set_xlabel(r"$t\;(r_0/v_0)$"); ax.set_ylabel(r"$|\mathbf{X}(t)-\mathbf{X}(0)|/|\mathbf{X}(0)|$")
    ax.set_title("Vectors that are NOT conserved")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_tolerance(study, path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
    for ax, method in zip(axs, ["DOP853", "RK45"]):
        rows = study[method]
        tol = [r["tol"] for r in rows]
        for i, (key, lab) in enumerate([("speed", r"$\max\,||\mathbf{v}|-1|$"),
                                        ("J", r"$\max|\Delta\mathbf{J}|/|\mathbf{J}|$"),
                                        ("pos", r"$\max|\mathbf{r}-\mathbf{r}_{\rm exact}|$")]):
            ax.loglog(tol, [max(r[key], 1e-17) for r in rows], marker=MARKERS[i], color=C[i], label=lab)
        ax.loglog(tol, [r["L"] for r in rows], marker=MARKERS[3], color=C[3], ls="--",
                  label=r"$\max|\Delta\mathbf{L}_{\rm mech}|/|\mathbf{L}|$ (physics, not error)")
        ax.loglog(tol, tol, color=MUTED, lw=1, ls=":", label="error = tol")
        ax.set_xlabel("rtol = atol")
        ax.set_title(f"{method}, $t\\in[0,{T_END:.0f}]$")
        ax.invert_xaxis()
    axs[0].set_ylabel("maximum deviation over the run")
    axs[0].legend(loc="lower left", fontsize=7.5)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    os.makedirs(RES_DIR, exist_ok=True)
    res, sol, (u, beta, a, b) = run_checks()
    fig_trajectory(u, beta, a, b, os.path.join(FIG_DIR, "simA_trajectory.png"))
    fig_conservation(sol, os.path.join(FIG_DIR, "simA_conservation.png"))
    fig_tolerance(res["tolerance_study"], os.path.join(FIG_DIR, "simA_tolerance.png"))
    with open(os.path.join(RES_DIR, "sim_A.json"), "w") as fh:
        json.dump(res, fh, indent=2)
    for k, v in res.items():
        if k != "tolerance_study":
            print(f"{k:40s} {v}")
    print("tolerance study (DOP853):")
    for r in res["tolerance_study"]["DOP853"]:
        print("  ", r)

    # hard checks: the script fails loudly if physics or numerics break
    assert res["max_speed_error"] < 1e-10
    assert res["max_rel_J_error"] < 1e-10
    assert res["max_position_error_vs_exact"] < 1e-8
    assert abs(res["beta_deg_numeric"] - res["beta_deg_predicted"]) < 1e-9
    assert res["max_rel_change_L_mech_vector"] > 0.1          # L_mech really changes
    assert res["max_rel_change_J_wrong_sign"] > 0.1           # wrong-sign J is not conserved
    print("Simulation A: all checks passed.")


if __name__ == "__main__":
    main()
