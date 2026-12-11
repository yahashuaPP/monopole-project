# AI_LOG — disclosure of AI use

The assignment allows AI in every part of the project on the condition of full disclosure.
This file lists every conversation that contributed to the project, with its transcript and a short
description of what it contributed. **Conversations used as trap experiments (Part 3) are
listed separately in [`traps/README.md`](traps/README.md)**, since they are data, not help.

| # | Date | Tool / model | Link | Part | What it contributed |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | Claude (claude.ai), Claude Opus 5.5 | transcript: [`ai_log/claude_project_chat_2026-12-10_11.md`](ai_log/claude_project_chat_2026-12-10_11.md) | Part 1 | I derived Part 1 by hand myself (`archive/monopole_part1_draft.tex`). Claude acted as a tutor: it checked the derivation; the lines marked `% CHANGE` are the points tightened in that check (absolute convergence of the volume integral, the distributional use of ∇·**E** = ρ/ε₀, bounding the surface terms, stating the quantization hypothesis, the k < 0 case of the cone half-angle). |
| 2 | 2026-12-09 | Claude (claude.ai) | transcript: [`ai_log/claude_code_review_2026-12-09.md`](ai_log/claude_code_review_2026-12-09.md) | Part 2 | Code review and grade of my first script (`archive/Simulation_monopoles_v1.py`). Found that my transverse-component test could not fail, that my d-sweep was measuring the cutoff error, suggested Richardson extrapolation, and wrote the revised version `archive/Simulation_monopoles_v2.py`. Transcript: [`ai_log/claude_code_review_2026-12-09.md`](ai_log/claude_code_review_2026-12-09.md). |
| 3 | 2026-12-10 | Claude (claude.ai), Claude Opus 5.5 | transcript: [`ai_log/claude_project_chat_2026-12-10_11.md`](ai_log/claude_project_chat_2026-12-10_11.md) | All | Turned my files into this repository. Restructured the code into `code/` with `run_all.py`; added the comparison with the exact solution (r² law and geodesic on the unrolled cone), the RK45 comparison and limiting cases to Simulation A; added the exact truncated-sphere formula L_z(R) = −1 + 2d/(3R) and its use as a benchmark, the mutation test and the bonus momentum check to Simulation B; wrote `code/trap_referee.py` (torsion test for planarity, r² law for random orbits, wrong-sign J); drafted `report/report.tex` from my Part 1 and my results, `README.md`, `traps/README.md`, `traps/earlier_rounds/round1/PROMPTS.md` and this file; analysed the trap transcripts and proposed the verdicts and diagnoses. Later in the same chat: proposed traps T3, T3b and T4 (with numerical checks added to `code/trap_referee.py`) and wrote the self-rating of all trap prompts in `traps/earlier_rounds/round1/PROMPTS.md` (clearly marked as Claude's prediction, not evidence). |
| 4 | 2026-12-11 | Claude (claude.ai), Claude Opus 5.5 | same chat as rows 1 and 3 | Part 3 | Read and scored the 60 Round 1 trap transcripts (now `traps/earlier_rounds/round1/T1`–`T4`) with the scoring rule fixed in `traps/earlier_rounds/round1/PROMPTS.md`, wrote `traps/results.csv` (verdict and reason per run), added `code/trap_stats.py` (Wilson intervals) and the checks of the models' own claims in `code/trap_referee.py`, rewrote Part 3 of the report and updated the self-rating with the observed results. |
| 5 | 2026-12-11 | Claude (claude.ai), Claude Opus 5.5 | same chat as rows 1 and 3 | Part 3 | Reorganised the traps into experiment rounds; wrote `traps/JOURNAL.md` (Round 0–1 analysis, hypothesis H1, Round 2 design and predictions) and `traps/round2/PROTOCOL.md` (new traps T5–T7, scoring rule); added the T6 winding-angle check to `code/trap_referee.py`. The idea of running rounds and building a better trap was mine; the trap wording and predictions were drafted by Claude. |
| 6 | 2026-12-11 | Claude (claude.ai), Claude Opus 5.5 | same chat as rows 1 and 3 | Bonus, reflection | I wrote Simulation C (Part C of my script, kept in `archive/Simulation_monopoles_v1_with_partC.py`) and the drafts of the Goldhaber section and the reflection. Claude organised Part C as `code/sim_c_field_momentum.py` (added the Richardson extrapolation and the assertions, and pointed out that the check L(a) − L(0) = −a × P is an identity on the grid), corrected the physics of my Goldhaber text (half-integer values only for odd n, the exchange/statistics step, the references) and edited the English of both texts. |
| 7 | 2026-12-11 | Claude (claude.ai), Claude Opus 5.5 | same chat as rows 1 and 3 | Part 3 (final round) | I ran the 60 Round 2 chats (ChatGPT, DeepSeek, Claude) and collected the share links in a spreadsheet. Claude opened every public link, proposed a verdict with a one-line reason for each run following `traps/round2/PROTOCOL.md`, found the duplicated DeepSeek link, and wrote the Round 2 results in the journal and the report. The single-file version of my simulation (`archive/Simulation_monopoles_v3.py`, 22/22 checks in `archive/output_v3.txt`) is kept for the record. |
| 8 | 2026-12-11 | Claude (claude.ai), Claude Opus 5.5 | this conversation (no transcript saved) | All | Graded the project against the assignment as an assessor. Opened and scored the replacement chats (DeepSeek T5 run 5, Claude T7 run 4). Made consistency edits across the report, README, journal, protocol, `results.csv` and the Simulation B docstring (sin β notation, run counts, explanation of the bounded integrand, page limit). I rewrote `traps/round2/PROTOCOL.md` in my own words (Claude added only the run notes at its end) and laid out the report in my own two-column template with an abstract, introduction, conclusions and references; Claude applied the corrections to it, generated its appendix table from `results.csv` and cut it to the page limit. The earlier single-column version is kept in `archive/claude_made_report/` (labelled as the Claude-made report). |

## How I checked the AI's work

* Every derivation in the report was derived by hand by me (Part 1) or checked against the simulations.
* Every number in the report comes from `results/*.json`, produced by `python run_all.py`,
  and every script stops with an assertion error if its checks fail.
* Tests were checked to be able to fail (mutation test in Simulation B; deliberately wrong
  vector **L**_mech + κ **r̂** in Simulation A).
* The exact finite-R formula used to validate Simulation B was checked against the numerical
  integral at 72 (d, R) pairs (agreement 7×10⁻¹⁶) before being used to remove the cutoff tail.

## Where AI misled or could have misled me

* ChatGPT (pilot) produced the conserved vector with the wrong sign (**J** = **L**_mech + k **r̂**);
  Simulation A shows it is not conserved.
* Claude Haiku 5.5 and Claude Sonnet 5 gave proofs that looked complete but skipped cases (planes not
  through the origin; circles not centred on the monopole); one Haiku run cited a nonexistent
  "standard result" to claim the orbit is planar.
* The verdicts in `traps/results.csv` were proposed by an AI (row 4). An AI grading AI answers is a
  risk; the borderline cases are marked in the notes (e.g. T2 Haiku run 2) and can be checked by anyone against the transcripts and links.
* Claude's own prediction of which trap would work best (T3) was wrong (0/14 failures).
* Round 2 verdicts were also proposed by an AI (including DeepSeek T5 run 5, the replacement chat).
  There are no saved transcripts for Round 2, only the public links. Two are judgement calls: ChatGPT T6 runs 2 and 4 state a wrong
  formula and then correct it in the same reply (scored FAIL); DeepSeek T6 run 3 is right but contains a false aside
  (scored PASS).
