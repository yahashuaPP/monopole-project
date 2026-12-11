"""Shared parameters for the charge-monopole project.

N is the last two digits of the student ID (as required by the assignment).
Change it here and every script picks it up.
"""
import numpy as np

N = 91                                  # last two digits of the student ID

# Simulation A (dimensionless units: m = r0 = v0 = 1)
KAPPA = 0.5 + N / 100                   # kappa = mu0 q qm / (4 pi m r0 v0) = 1.41
THETA0_DEG = 30 + N / 2                 # angle between v0 and r0_hat   = 75.5 deg
THETA0 = np.radians(THETA0_DEG)

# Simulation B units: 4 pi eps0 = 1, mu0 eps0 = 1, q = qm = 1
# => exact answer  L_field = -mu0 q qm/(4 pi) z_hat = -z_hat,  i.e.  Lz = -1
LZ_EXACT = -1.0

FIG_DIR = "figures"
RES_DIR = "results"
