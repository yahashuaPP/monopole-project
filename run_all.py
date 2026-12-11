"""Reproduce every figure and every number in the report.

    python run_all.py

Writes figures/*.png and results/*.json.  Each script also contains hard
assertions, so a run that finishes with "all checks passed" three times has
re-validated the physics and the numerics.  Total runtime: about 15 s.
"""
import runpy
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
for script in ["sim_a_trajectory.py", "sim_b_field_angular_momentum.py", "sim_c_field_momentum.py",
               "trap_referee.py",
               "trap_stats.py", "make_trap_tables.py"]:
    print(f"\n===== {script} =====")
    runpy.run_path(os.path.join("code", script), run_name="__main__")
