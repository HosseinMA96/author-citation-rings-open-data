# f21 paired screening comparison: results log (POSTHOC.md round 9, P22; post hoc)

Written 2026-12-09 from the existing run records, which until then were logged only in `../../FINDINGS.md` (post hoc
round 9) and `../../paper/CHANGELOG.md` (v0.14). No run was added or changed.

Runs `f21_screenpair_20261128_01` (VM, started 2026-11-28T06:45:25Z, 18.0 s) and `f21_screenpair_20261128_02` (VM,
started 2026-11-28T06:46:07Z, 10.7 s). Same script (SHA-256 `7b4a6c39...` in `run.json`), frozen scores
`f05_scores_20261126_01`, the A5 resamples of `f06_eval_20261126_02`, seed 20261126, 1,000 paired Poisson resamples, cut-offs
1,000 and 10,000. Both record the SHA-256 of `POSTHOC.md` with the round 9 plan (`74541e2d...`). `_02` is cited because
it also kept `stdout.log`; its results are identical to `_01`. These are the last post hoc runs of the project.

Checks before interpretation: frozen specification and scores verified; primary population 793,299 authors with 2,419
positives; the six marginal precision estimates and intervals for S1, journal risk J and the rule score R, and the
pre-specified S1-minus-J difference at 1,000 (-1.40 points, -2.30 to -0.60), reproduce f06 A5.

| Journal risk minus R, percentage points | Point | 95% paired interval |
|---|---:|---:|
| Top 1,000 | 0.50 | -0.50 to 1.60 |
| Top 10,000 | 0.94 | 0.65 to 1.22 |

Reading: at 1,000 the interval includes zero, so the higher point precision of J does not establish superiority over R
at that cut-off. Used in the paper's Results ("Screening value") and Discussion.
