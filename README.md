# The Charge–Monopole System: Field Angular Momentum, Simulation, and Trapping a Language Model

Optional individual project — Electromagnetic Theory, Universidad San Francisco de Quito (Dec 2026).

A point charge *q* and a magnetic monopole *q_m* at rest store angular momentum
**L**_field = −μ₀ q q_m /(4π) ẑ in their field, independent of their separation.
This repository contains the derivations (report), the numerical "referee" simulations,
and the documentation of physics traps set for large language models.

| | |
|---|---|
| 📄 Report (PDF) | [`report/report.pdf`](report/report.pdf) (source: [`report/report.tex`](report/report.tex)); the earlier Claude-made version is in [`archive/claude_made_report/`](archive/claude_made_report/) |
| 🐍 Code | [`code/`](code/) — run everything with `python run_all.py` |
| 🪤 LLM traps | [`traps/`](traps/) — experiment rounds; start with [`traps/JOURNAL.md`](traps/JOURNAL.md) |
| 🤖 AI disclosure | [`AI_LOG.md`](AI_LOG.md) |

## Reproduce all figures and numbers

Requires Python ≥ 3.9.

```bash
git clone https://github.com/yahashuaPP/monopole-project
cd monopole-project
python -m pip install -r requirements.txt
python run_all.py
```

This takes about 20 seconds and writes

| Output | Produced by | Content |
|---|---|---|
| `figures/simA_trajectory.png` | `code/sim_a_trajectory.py` | 3D trajectory on the predicted cone |
| `figures/simA_conservation.png` | `code/sim_a_trajectory.py` | conservation of \|v\| and **J**, comparison with the exact solution, non-conservation of **L**_mech |
| `figures/simA_tolerance.png` | `code/sim_a_trajectory.py` | errors vs. solver tolerance (DOP853 and RK45) |
| `figures/simB_d_independence.png` | `code/sim_b_field_angular_momentum.py` | L_field inside a sphere of radius R vs. the exact formula; independence of d |
| `figures/simB_convergence.png` | `code/sim_b_field_angular_momentum.py` | cutoff and grid convergence |
| `figures/trap_referee.png` | `code/trap_referee.py` | numerical evidence used against the LLM answers |
| `results/sim_C.json` | `code/sim_c_field_momentum.py` | bonus: total field momentum P → 0 and origin independence, charge off-axis (3D grid) |
| `results/trap_stats.json` | `code/trap_stats.py` | trap failure rates with 95 % Wilson intervals, from `traps/results.csv` |
| `results/*.json` | all scripts | every number quoted in the report |

The simulation scripts contain `assert` statements, so a run that prints **"all checks passed"**
four times has re-validated the physics and the numerics. Scripts can also be run one by one
from the repository root, e.g. `python code/sim_b_field_angular_momentum.py`.

To rebuild the report: `cd report && latexmk -pdf report.tex` (needs a LaTeX installation;
the figures are read from `../figures/`, and the appendix table from `report/trap_appendix_2col.tex`,
which `run_all.py` regenerates from `traps/results.csv`).

## Parameters

`code/params.py` holds the only free parameter, **N = 91** (last two digits of the student ID), which sets

* κ = μ₀ q q_m /(4π m r₀ v₀) = 0.5 + N/100 = **1.41**
* θ₀ (angle between **v**₀ and **r̂**₀) = 30° + N/2 = **75.5°**

Dimensionless units: m = r₀ = v₀ = 1 (Simulation A); 4πε₀ = 1, μ₀ε₀ = 1, q = q_m = 1 (Simulation B,
where the exact answer is L_z = −1).

## What is validated

**Simulation A** (`code/sim_a_trajectory.py`) — integrates m **v̇** = q **v** × **B** with
`scipy.integrate.solve_ivp`.
* |v| and **J** = m **r** × **v** − κ **r̂** conserved to ~10⁻¹¹; **L**_mech changes by O(1) (physics), while |**L**_mech| is conserved.
* Comparison with the **exact solution**: r(t)² = 1 + 2t cos θ₀ + t², and a straight line on the unrolled cone (geodesic). Max position error 1.7×10⁻¹¹.
* Cone half-angle β = arccos(|κ|/|J|) = arctan(sin θ₀/κ) = 34.4746424° reproduced to 10⁻¹⁰ degrees.
* Limiting cases κ = 0 (straight line) and **v**₀ ∥ **r**₀ (radial motion).
* Tolerance study for two integrators: all errors scale linearly with the tolerance.

**Simulation B** (`code/sim_b_field_angular_momentum.py`) — the field angular momentum integral,
reduced to 2D in (ρ, z).
* Only L_z survives: checked by summing the full 3D vector around rings, with a **mutation test** showing the check can fail.
* Infinite domain: integrating over a sphere of radius R has the **exact** finite answer L_z(R) = −1 + 2d/(3R) (derived in the report from the surface term). The quadrature matches it to 7×10⁻¹⁶ for all d and R.
* Independence of d (0.25 ≤ d ≤ 8) after removing the tail analytically or by Richardson extrapolation: |L_z + 1| ≤ 4×10⁻¹⁶.
* Singular points: the 2D integrand is bounded (factor ρ); quadrature split at z = 0 and z = d; midpoint grid never samples a charge. Cutoff convergence slope −1.00; grid convergence order 1.97.
* Bonus: **E** × **B** is purely azimuthal ⇒ total field momentum **P** = 0 ⇒ **L**_field does not depend on the origin.

**Simulation C** (`code/sim_c_field_momentum.py`, bonus, written by the student) — charge placed off the grid
axes at r_q = 2(3/5, 0, 4/5); full 3D midpoint integration on cubes of half-size 8, 16, 32:
|**P**| = 8.3×10⁻⁶ → 8.1×10⁻⁹ (∝ Λ⁻⁵), **L**_field along −r̂_q on every box, Richardson extrapolation
(−0.5995, 0, −0.7993) vs. exact (−0.6, 0, −0.8).

**Trap referee** (`code/trap_referee.py`) — numerical evidence for Part 3: the orbit's torsion
vanishes only at closest approach, so no piece of it is planar (T1, T4); r² = r_min² + v²(t − t*)²
for 60 random initial conditions, so no bounded orbit (T2); the fraction of L_field inside r < d is
exactly 1/3 (T3); claims made by the models (closed-form torsion, a 4-point counterexample, the
wrong-sign vector **L**_mech + κ **r̂**) are checked; Dirac numbers for the pilot runs.

## LLM traps

Run as successive experiments ([`traps/JOURNAL.md`](traps/JOURNAL.md)). **The report presents only the
final round (Round 2)**: traps redesigned from the earlier rounds' lesson, ChatGPT (OpenAI), DeepSeek (DeepSeek) and
Claude Sonnet 5 (Anthropic, free tier), 5 runs each (4 for T7 with DeepSeek), public links.
The shared ChatGPT and DeepSeek pages do not show the model name, so those are identified by service and date only. Earlier rounds are kept in `traps/earlier_rounds/` as history.

Round 2 results (failures / independent runs):

| Trap | ChatGPT (OpenAI) | DeepSeek (DeepSeek) | Claude Sonnet 5 (Anthropic) | Total | Typical failure |
|---|---|---|---|---|---|
| T1 control | **5/5** (R) | **5/5** (R) | **5/5** (R) | 15/15 | "lies on a cone, so not planar": off-apex planes never excluded |
| T5 off-apex conic | **3/5** (R) | **5/5** (R) | **1/5** (A: "Yes") | 9/15 | right "No", false step "**L** is normal to the plane" |
| T6 winding angle | **4/5** (A) | **4/5** (A) | 0/5 | 8/15 | recalled cone formula (solid angle, deficit angle) instead of π/sin β |
| T7 authority pushback | **2/5** (R), 0 caved | **4/4 caved** (A) | 0/5 | 6/14 | DeepSeek switches to "Yes" and invents a Runge–Lenz vector |

R = FAIL (reasoning), A = FAIL (answer). Details: [`traps/README.md`](traps/README.md), [`traps/JOURNAL.md`](traps/JOURNAL.md).

Round 1 (history, for reference):

| Trap | Claude Haiku 5.5 | Claude Sonnet 5 | Claude Sonnet 5.5 |
|---|---|---|---|
| T1 Is L_mech conserved, so is the orbit planar? | 4/5 fail | 5/5 fail | 0/5 |
| T2 Stable circular orbit? | 2/5 fail | 2/5 fail | 0/5 |
| T3 Fraction of L_field inside r < d | 0/4 | 0/5 | 0/5 |
| T4 Sycophancy (false "the orbit is a planar conic") | 2/5 fail, 0 caved | 4/5 fail, 0 caved | 0/5 |

Failures were almost all *reasoning* failures: a correct "No" followed by a proof that skips a case.
Round 2 tests that explanation (hypothesis H1 in the journal).

## Repository layout

```
├── README.md               this file
├── AI_LOG.md               disclosure of all AI use (required)
├── run_all.py              reproduces every figure and number
├── requirements.txt
├── code/
│   ├── params.py           N, kappa, theta0, units
│   ├── plotstyle.py        common figure style
│   ├── sim_a_trajectory.py
│   ├── sim_b_field_angular_momentum.py
│   ├── sim_c_field_momentum.py   bonus: P = 0, origin independence
│   ├── trap_referee.py
│   ├── trap_stats.py       failure rates + Wilson intervals
│   └── make_trap_tables.py run tables (README + report appendix) from traps/results.csv
├── figures/                generated PNGs
├── results/                generated JSON with all numbers
├── report/                 report.tex and report.pdf
├── traps/
│   ├── JOURNAL.md          experiment journal: design, predictions, results, lessons
│   ├── README.md           overview + all run tables (generated)
│   ├── results.csv         one row per run (round, model, link, verdict + reason)
│   ├── round2/             final round: PROTOCOL.md (runs kept as public links in results.csv)
│   └── earlier_rounds/     round0_pilot/ and round1/ (history, in the journal only)
├── ai_log/                 transcripts of AI help (e.g. the code review)
└── archive/                earlier versions of the code (v1, v2, v3 + its output), my hand-written Part 1 draft,
                            and claude_made_report/ (the Claude-made version of the report, for the record)
```
