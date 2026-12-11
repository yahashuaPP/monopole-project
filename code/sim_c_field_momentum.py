"""Simulation C (bonus): total field momentum P = 0, so L_field does not depend on the origin.

Written by the student (Part C of the original script, see archive/); organised as a module, with
convergence checks and assertions added.

Set-up.  The charge is put OFF the z axis, at r_q = d (3/5, 0, 4/5) with d = 2, so a Cartesian grid
has no symmetry that could make P vanish by construction.  Units as in Simulation B:
    B = r / r^3,  E = (r - r_q) / |r - r_q|^3,  eps0 = 1/(4 pi)   =>   L_field = -r_q_hat.
Method: 3D composite midpoint rule on the cube [-Lam, Lam]^3 (midpoints never hit the monopole at
the origin or the charge at r_q for the grids used here).

What is a test and what is not.
  * L(a) - L(0) = -a x P holds IDENTICALLY on any grid ((r - a) x F - r x F = -a x F), so checking it
    only checks arithmetic.  The physics is in the two convergence statements:
  * P -> 0 as the box grows (it decays like Lam^-5 here), and
  * L(0) -> -r_q_hat: the direction is right on every box, the magnitude converges like 1/Lam
    (removed by Richardson extrapolation 2 L(2 Lam) - L(Lam)).
Together with the identity, P = 0 means L is the same about every origin.

Run from the repository root:  python code/sim_c_field_momentum.py
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from params import RES_DIR  # noqa: E402

RQ = np.array([1.2, 0.0, 1.6])          # d = 2, direction (3/5, 0, 4/5)
A_SHIFT = np.array([0.7, -0.4, 0.9])    # arbitrary new origin
L_EXACT = -RQ / np.linalg.norm(RQ)


def part_c(lam, h, a=A_SHIFT):
    """Return P, L about the origin, L about a (all times eps0 dV)."""
    n = int(round(2 * lam / h))
    c = -lam + (np.arange(n) + 0.5) * h
    X, Y = np.meshgrid(c, c, indexing="ij")
    P = np.zeros(3)
    L0 = np.zeros(3)
    L1 = np.zeros(3)
    for zz in c:
        x, y, z = X, Y, np.full_like(X, zz)
        r3 = (x * x + y * y + z * z) ** 1.5
        Bx, By, Bz = x / r3, y / r3, z / r3
        dx, dy, dz = x - RQ[0], y - RQ[1], z - RQ[2]
        s3 = (dx * dx + dy * dy + dz * dz) ** 1.5
        Ex, Ey, Ez = dx / s3, dy / s3, dz / s3
        Fx, Fy, Fz = Ey * Bz - Ez * By, Ez * Bx - Ex * Bz, Ex * By - Ey * Bx      # E x B
        P += [Fx.sum(), Fy.sum(), Fz.sum()]
        L0 += [(y * Fz - z * Fy).sum(), (z * Fx - x * Fz).sum(), (x * Fy - y * Fx).sum()]
        x2, y2, z2 = x - a[0], y - a[1], z - a[2]
        L1 += [(y2 * Fz - z2 * Fy).sum(), (z2 * Fx - x2 * Fz).sum(), (x2 * Fy - y2 * Fx).sum()]
    f = h ** 3 / (4 * np.pi)            # eps0 * dV
    return P * f, L0 * f, L1 * f


def main():
    os.makedirs(RES_DIR, exist_ok=True)
    rows = []
    for lam, h in [(8, 0.2), (16, 0.2), (16, 0.1), (32, 0.2)]:
        P, L0, L1 = part_c(lam, h)
        rows.append({"box_half_size": lam, "h": h, "P": P.tolist(), "L_origin": L0.tolist(),
                     "L_shifted": L1.tolist(),
                     "identity_residual": float(np.max(abs((L1 - L0) + np.cross(A_SHIFT, P)))),
                     "direction_error": float(np.linalg.norm(L0 / np.linalg.norm(L0) - L_EXACT)),
                     "magnitude_error": float(abs(np.linalg.norm(L0) - 1))})
        print(f"box {lam:3d}  h {h}:  |P| = {np.linalg.norm(P):.2e}   L(0) = {np.round(L0, 5)}   "
              f"|L(a) - L(0)| = {np.linalg.norm(L1 - L0):.2e}")
    by = {(r["box_half_size"], r["h"]): r for r in rows}
    rich = 2 * np.array(by[(32, 0.2)]["L_origin"]) - np.array(by[(16, 0.2)]["L_origin"])
    res = {"r_q": RQ.tolist(), "shift_a": A_SHIFT.tolist(), "L_exact": L_EXACT.tolist(), "runs": rows,
           "L_richardson_16_32": rich.tolist(),
           "richardson_error": float(np.linalg.norm(rich - L_EXACT)),
           "P_decay_exponent_16_32": float(np.log2(np.linalg.norm(by[(16, 0.2)]["P"])
                                                   / np.linalg.norm(by[(32, 0.2)]["P"])))}
    print(f"Richardson 2 L(32) - L(16) = {np.round(rich, 4)}   (exact {L_EXACT}),"
          f" error {res['richardson_error']:.1e};  |P| ~ Lam^-{res['P_decay_exponent_16_32']:.1f}")
    with open(os.path.join(RES_DIR, "sim_C.json"), "w") as fh:
        json.dump(res, fh, indent=2)

    norms = [np.linalg.norm(by[(lam, 0.2)]["P"]) for lam in (8, 16, 32)]
    assert norms[0] > norms[1] > norms[2] and norms[2] < 1e-7          # P -> 0
    assert all(r["direction_error"] < 1e-3 for r in rows)              # L along -r_q_hat
    assert res["richardson_error"] < 2e-3                              # |L| -> 1
    assert all(r["identity_residual"] < 1e-12 for r in rows)           # arithmetic only
    print("Simulation C: all checks passed.")


if __name__ == "__main__":
    main()
