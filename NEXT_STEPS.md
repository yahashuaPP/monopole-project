# NEXT_STEPS — what is left (updated 11 Dec 2026, 12:30)

Deadline: **Friday 11 Dec 2026, 23:00**. Delete this file before the final commit (or keep it).

## A. Round 2 = the final round (the only one in the report) — about 1.5 h

Rounds 0–1 are now in `traps/earlier_rounds/` (history, journal only). Part 3 of the report already has the
Round 2 design, referee and empty result table; it is filled once the 40 runs are scored.

Full instructions: `traps/round2/PROTOCOL.md`. Summary:

- [ ] (Optional, 2 min) Write your own predictions in `traps/JOURNAL.md`, Round 2, **before** running.
- [ ] 40 chats: traps T1, T5, T6, T7 × {Claude Sonnet 5, ChatGPT free} × 5 runs.
      For each: new chat → paste prompt (T7: send the pushback as 2nd message) →
      **Share → copy link → never delete** → save transcript as `traps/round2/<trap>/<model> (<run>).md` →
      fill `date` and `link` in `traps/results.csv`.
- [ ] Record the exact ChatGPT model name the app shows (rename "ChatGPT (free)" in the CSV and file names
      if you like, consistently).
- [ ] Tell me when it's ready: I score the 40 runs with the fixed rule, fill the journal's Results /
      "Was H1 supported?", Table 2 and the Results paragraphs of Part 3.

## B. Required before submitting — about 1 h

- [ ] Re-read the AI-proposed verdicts of Round 2 once scored (Round 1 is history; optional). Change any you disagree with, then `python run_all.py`.
- [ ] Report TODOs: full name + student ID, GitHub URL, exact ChatGPT model name, Round 2 results (after scoring),
      Section 4 reflection (now your text; resolve the red note; add Round 2 if you like).
- [ ] AI_LOG.md: fill `[LINK]`, `[date]`, `[model]`; check rows 1, 4, 5; remove the ⚠️ note.
- [ ] Rebuild the PDF (`cd report` → `latexmk -pdf report.tex`, or Overleaf with `report.tex`,
      `trap_appendix.tex` and `figures/`). Zero "TODO" in the PDF; main text ≤ 6 pages.

## C. Bonus — done (check)

- [x] Simulation C (P = 0, origin independence) in the report and in `run_all.py`.
- [x] Goldhaber section in the report (your text, physics and English corrected — re-read it).
- [ ] Reflection: re-read your edited text in Section 4 and resolve the red "check this sentence" note.

## D. Publish and submit — 15 min

- [ ] VS Code → Source Control → Initialize Repository → Publish to GitHub → **Public**.
- [ ] `python run_all.py` passes → Commit → Sync. Check the repo in a private window.
- [ ] Upload `report/report.pdf` + repo link to D2L.
- [ ] Be ready to explain: why L_field doesn't depend on d; L_z(R) = −1 + 2d/(3R); J conserved and the cone;
      why "on a cone" ≠ "not planar" (torsion, T5); Δφ = π/sin β (unrolled cone, T6); r² law (T2); how the
      rounds were designed and scored; why the Round 1 links are missing.
