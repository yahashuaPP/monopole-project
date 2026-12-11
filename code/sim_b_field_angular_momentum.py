"""Simulation B: the angular momentum stored in the static field of a charge and a monopole.

Geometry: monopole at the origin, charge q at (0, 0, d).
Units:    4 pi eps0 = 1, mu0 eps0 = 1, q = qm = 1, so
          E = (r - d z_hat)/|r - d z_hat|^3,   B = r/r^3,
          L_field = eps0 * int r x (E x B) d^3r = (1/4pi) int r x (E x B) d^3r,
          and Part 1 predicts L_field = -mu0 q qm/(4 pi) z_hat = -z_hat  (Lz = -1).

Reduction to 2D.  r x (E x B) = E (r.B) - B (r.E) = [E - r_hat (r_hat.E)] / r.
Both E and B lie in the (rho, z) half-plane through the point, so the vector
has no phi-component, and its rho-component points along rho_hat, whose
average over phi is zero.  Only the z-component survives the phi-integral:
          Lz = (1/4pi) int_0^inf drho int dz  2 pi rho [E_z - (z/r)(r_hat.E)] / r.
The script CHECKS this claim instead of assuming it (full 3D vector summed
around rings, plus a mutation test that proves the check can fail).

Singularities.  The 2D integrand g(rho, z) is bounded everywhere.  At the monopole
g ~ rho/r, which is bounded.  Near the charge (distance s, angle alpha measured from the
z axis at the charge) the TRANSVERSE field E - r_hat(r_hat.E) is ~ sin(alpha)/s^2, so
rho*|E_perp| ~ 1/s alone would diverge; but only its z-component enters, and that carries
another factor sin(theta) ~ rho/d = s sin(alpha)/d; with rho = s sin(alpha) this gives
g -> -2 pi sin^3(alpha)/d, which is finite (only discontinuous at the charge: its limit
depends on alpha).  We (i) split the z-integration
at z = 0 and z = d so the adaptive quadrature never straddles a charge, and (ii) in the
grid method use midpoints, which never land on a charge.

Infinite domain.  We integrate over a sphere of radius R about the monopole.
Part 1's integration by parts gives the EXACT truncated value
          Lz(R) = -1 + 2d/(3R)          (R > d)
          Lz(R) = -R^2/(3 d^2)          (R < d)
(only the l = 1 Legendre term of the flux through the sphere survives).  This is
used (a) as a strong validation of the quadrature at every R and (b) to remove
the tail.  As a check that does not use the formula we also use Richardson
extrapolation  2 Lz(2R) - Lz(R).  Note: because the tail is exactly 2d/(3R), both
remove it exactly, so the 1e-16 d-independence is guaranteed once the quadrature matches
the formula; the real numerical evidence is that agreement at every (d, R).

Run from the repository root:  python code/sim_b_field_angular_momentum.py
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import dblquad

sys.path.insert(0, os.path.dirname(__file__))
from params import LZ_EXACT, FIG_DIR, RES_DIR       # noqa: E402
from plotstyle import plt, C, MARKERS, INK, MUTED   # noqa: E402

EPS = dict(epsabs=1e-11, epsrel=1e-11)


# --------------------------------------------------------------------------- #
# Integrand
# --------------------------------------------------------------------------- #
def g(rho, z, d):
    """2 pi rho * z-component of r x (E x B); bounded integrand in the (rho, z) plane."""
    s3 = (rho ** 2 + (z - d) ** 2) ** 1.5
    E_rho = rho / s3
    E_z = (z - d) / s3
    r = np.sqrt(rho ** 2 + z ** 2)
    rhat_E = (rho * E_rho + z * E_z) / r
    return 2 * np.pi * rho * (E_z - (z / r) * rhat_E) / r


def integrand_xyz(pos, d):
    """Full Cartesian vector r x (E x B) at a 3D point, built directly from E and B."""
    sep = pos - np.array([0.0, 0.0, d])
    E = sep / np.linalg.norm(sep) ** 3
    B = pos / np.linalg.norm(pos) ** 3
    return np.cross(pos, np.cross(E, B))


def momentum_density_xyz(pos, d):
    """Linear momentum density E x B (bonus: total field momentum)."""
    sep = pos - np.array([0.0, 0.0, d])
    E = sep / np.linalg.norm(sep) ** 3
    B = pos / np.linalg.norm(pos) ** 3
    return np.cross(E, B)


# --------------------------------------------------------------------------- #
# Integrals
# --------------------------------------------------------------------------- #
def Lz_sphere(d, R):
    """Lz inside the sphere |r| < R (adaptive quadrature, split at the charges)."""
    rho_max = lambda z: np.sqrt(max(R * R - z * z, 0.0))
    cuts = sorted({-R, 0.0, min(d, R), R})
    tot = 0.0
    for z0, z1 in zip(cuts[:-1], cuts[1:]):
        if z1 > z0:
            tot += dblquad(lambda rho, z: g(rho, z, d), z0, z1, 0.0, rho_max, **EPS)[0]
    return tot / (4 * np.pi)


def Lz_sphere_exact(d, R):
    return -1.0 + 2.0 * d / (3.0 * R) if R >= d else -R ** 2 / (3.0 * d ** 2)


def Lz_box(d, Lam):
    """Lz inside the cylinder rho < Lam, |z| < Lam (the original cutoff geometry)."""
    tot = 0.0
    for z0, z1 in [(-Lam, 0.0), (0.0, d), (d, Lam)]:
        tot += dblquad(lambda rho, z: g(rho, z, d), z0, z1, 0.0, Lam, **EPS)[0]
    return tot / (4 * np.pi)


def Lz_grid(d, Lam, h):
    """Composite midpoint rule on the cylinder box (independent of scipy)."""
    rho = (np.arange(int(round(Lam / h))) + 0.5) * h
    z = -Lam + (np.arange(int(round(2 * Lam / h))) + 0.5) * h
    RHO, Z = np.meshgrid(rho, z, indexing="ij")
    return g(RHO, Z, d).sum() * h * h / (4 * np.pi)


# --------------------------------------------------------------------------- #
# Checks
# --------------------------------------------------------------------------- #
def ring_check(g_func, n_rings=5, n_phi=64, seed=0):
    """Sum the full 3D vector around rings; return worst transverse part and worst z mismatch."""
    rng = np.random.default_rng(seed)
    ph = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    worst_xy, worst_z = 0.0, 0.0
    for _ in range(n_rings):
        rho, z = rng.uniform(0.1, 3.1), rng.uniform(-3, 3)
        ring = np.array([integrand_xyz(np.array([rho * np.cos(p), rho * np.sin(p), z]), 1.0)
                         for p in ph])
        Ix, Iy, Iz = ring.mean(axis=0) * 2 * np.pi      # = int dphi of the vector
        worst_xy = max(worst_xy, abs(Ix), abs(Iy))
        worst_z = max(worst_z, abs(Iz - g_func(rho, z, 1.0) / rho) / abs(Iz))
    return worst_xy, worst_z


def momentum_ring_check(n_rings=5, n_phi=64, seed=1):
    """Bonus: E x B is purely azimuthal, so int dphi (E x B) = 0 on every ring => P = 0."""
    rng = np.random.default_rng(seed)
    ph = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    worst, worst_phi_frac = 0.0, 0.0
    for _ in range(n_rings):
        rho, z = rng.uniform(0.1, 3.1), rng.uniform(-3, 3)
        vecs = np.array([momentum_density_xyz(np.array([rho * np.cos(p), rho * np.sin(p), z]), 1.0)
                         for p in ph])
        worst = max(worst, np.abs(vecs.mean(axis=0)).max() / np.linalg.norm(vecs, axis=1).max())
        # fraction of E x B that is NOT azimuthal
        phihat = np.stack([-np.sin(ph), np.cos(ph), np.zeros_like(ph)], axis=1)
        non_az = vecs - (vecs * phihat).sum(1)[:, None] * phihat
        worst_phi_frac = max(worst_phi_frac, np.linalg.norm(non_az, axis=1).max()
                             / np.linalg.norm(vecs, axis=1).max())
    return worst, worst_phi_frac


def _ticks(ax, values):
    """Label only the x values actually used (avoids overlapping log minor labels)."""
    ax.set_xticks(values, [f"{v:g}" for v in values])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    os.makedirs(RES_DIR, exist_ok=True)
    res = {}

    # 1. Only Lz survives (and the check is able to fail)
    xy, zmis = ring_check(g)
    res["ring_max_transverse"] = xy
    res["ring_max_rel_z_mismatch_vs_g"] = zmis
    _, zmis_bad = ring_check(lambda rho, z, d: -g(rho, z, d))        # mutation: flipped sign
    res["ring_mutation_test_rel_mismatch"] = zmis_bad
    assert xy < 1e-12 and zmis < 1e-12 and zmis_bad > 1.0

    # Bonus: total linear momentum vanishes
    pmax, nonaz = momentum_ring_check()
    res["bonus_ring_mean_ExB_over_max"] = pmax
    res["bonus_non_azimuthal_fraction_of_ExB"] = nonaz

    # 2. Truncated sphere: quadrature vs exact formula, several d (collapse in R/d)
    ds = [0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
    ratios = [0.25, 0.5, 0.75, 1.0, 1.5, 2, 4, 8, 16, 32, 64, 128]
    sphere = {}
    worst = 0.0
    for d in ds:
        rows = []
        for q in ratios:
            R = q * d
            num = Lz_sphere(d, R)
            ex = Lz_sphere_exact(d, R)
            worst = max(worst, abs(num - ex))
            rows.append((R, num, ex))
        sphere[d] = rows
    res["sphere_max_abs_error_vs_truncated_exact"] = worst
    assert worst < 1e-8

    # 3. d-independence: fixed R = 50 (raw), tail-corrected, and Richardson
    R0 = 50.0
    dsweep = []
    for d in ds:
        raw = Lz_sphere(d, R0)
        rich = 2 * Lz_sphere(d, 2 * R0) - raw
        dsweep.append({"d": d, "raw_R50": raw, "tail_corrected": raw - 2 * d / (3 * R0),
                       "richardson": rich})
    res["d_sweep"] = dsweep
    res["d_sweep_max_dev_tail_corrected"] = max(abs(r["tail_corrected"] - LZ_EXACT) for r in dsweep)
    res["d_sweep_max_dev_richardson"] = max(abs(r["richardson"] - LZ_EXACT) for r in dsweep)
    assert res["d_sweep_max_dev_richardson"] < 1e-8

    # 4. Cutoff convergence (d = 1), sphere and cylinder box
    cut = [2.5, 5, 10, 20, 40, 80, 160]
    conv_sphere = [abs(Lz_sphere(1.0, c) - LZ_EXACT) for c in cut]
    conv_box = [abs(Lz_box(1.0, c) - LZ_EXACT) for c in cut]
    slope_s = np.polyfit(np.log(cut[2:]), np.log(conv_sphere[2:]), 1)[0]
    slope_b = np.polyfit(np.log(cut[2:]), np.log(conv_box[2:]), 1)[0]
    res["cutoff"] = {"R": cut, "sphere_err": conv_sphere, "box_err": conv_box,
                     "sphere_slope": slope_s, "box_slope": slope_b,
                     "box_Richardson_80_160": 2 * Lz_box(1.0, 160) - Lz_box(1.0, 80)}

    # 5. Grid convergence: midpoint rule vs adaptive quadrature on the same box
    Lam = 10.0
    ref = Lz_box(1.0, Lam)
    hs = [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125]
    gerr = [abs(Lz_grid(1.0, Lam, h) - ref) for h in hs]
    order = np.polyfit(np.log(hs), np.log(gerr), 1)[0]
    res["grid"] = {"Lam": Lam, "ref_dblquad": ref, "h": hs, "err": gerr, "observed_order": order}

    with open(os.path.join(RES_DIR, "sim_B.json"), "w") as fh:
        json.dump(res, fh, indent=2, default=float)

    # ------------------------------ figures -------------------------------- #
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.7))
    ax = axs[0]
    q = np.logspace(np.log10(0.2), np.log10(150), 400)
    ax.semilogx(q, [Lz_sphere_exact(1.0, x) for x in q], color=MUTED, lw=1.2,
                label=r"exact truncated value $L_z(R)$")
    for i, d in enumerate(ds):
        R, num, _ = zip(*sphere[d])
        ax.semilogx(np.array(R) / d, num, MARKERS[i], color=C[i], ms=5, mfc="none", mew=1.2,
                    label=f"quadrature, d = {d:g}")
    ax.axhline(LZ_EXACT, color=INK, lw=0.8, ls=":")
    ax.text(160, -0.96, r"$L_z=-\mu_0 q q_m/4\pi$", ha="right", va="bottom", fontsize=8.5, color=INK)
    ax.set_xlabel(r"sphere radius / separation,  $R/d$")
    ax.set_ylabel(r"$L_z(R)\;\;[\mu_0 q q_m/4\pi]$")
    ax.set_title("Field angular momentum inside a sphere of radius R")
    ax.legend(loc="upper right", ncol=1, fontsize=7.5)
    ax = axs[1]
    dd = [r["d"] for r in dsweep]
    ax.loglog(dd, [abs(r["raw_R50"] - LZ_EXACT) for r in dsweep], MARKERS[0] + "-", color=C[0],
              label=r"raw, fixed $R=50$")
    ax.loglog(dd, [max(abs(r["tail_corrected"] - LZ_EXACT), 1e-16) for r in dsweep], MARKERS[1] + "-",
              color=C[1], label=r"$L_z(50)-2d/(3R)$")
    ax.loglog(dd, [max(abs(r["richardson"] - LZ_EXACT), 1e-16) for r in dsweep], MARKERS[2] + "-",
              color=C[2], label=r"Richardson $2L_z(2R)-L_z(R)$")
    ax.set_xlabel("separation d"); ax.set_ylabel(r"$|L_z+1|$")
    ax.set_title(r"Independence of $d$ (sphere, $R=50$)")
    _ticks(ax, dd)
    ax.legend(loc="center right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "simB_d_independence.png"))
    plt.close(fig)

    fig, axs = plt.subplots(1, 2, figsize=(10, 3.5))
    ax = axs[0]
    ax.loglog(cut, conv_sphere, MARKERS[0] + "-", color=C[0], label=f"sphere (slope {slope_s:.2f})")
    ax.loglog(cut, conv_box, MARKERS[1] + "-", color=C[1], label=f"cylinder box (slope {slope_b:.2f})")
    cc = np.array(cut)
    ax.loglog(cc, 2 / (3 * cc), color=MUTED, ls=":", lw=1.2, label=r"$2d/(3R)$ (analytic tail)")
    ax.set_xlabel("cutoff R (sphere radius or box half-size), d = 1")
    ax.set_ylabel(r"$|L_z(R)+1|$")
    ax.set_title("Cutoff convergence")
    _ticks(ax, cut)
    ax.legend()
    ax = axs[1]
    ax.loglog(hs, gerr, MARKERS[2] + "-", color=C[2], label=f"midpoint grid (order {order:.2f})")
    hh = np.array(hs)
    ax.loglog(hh, gerr[0] * (hh / hh[0]) ** 2, color=MUTED, ls=":", lw=1.2, label=r"$\propto h^2$")
    ax.set_xlabel("grid spacing h"); ax.set_ylabel("|grid - adaptive quadrature|")
    ax.set_title(r"Grid convergence (box $\Lambda=10$, d = 1)")
    _ticks(ax, hs)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "simB_convergence.png"))
    plt.close(fig)

    for k, v in res.items():
        print(f"{k:42s} {v}")
    print("Simulation B: all checks passed.")


if __name__ == "__main__":
    main()
