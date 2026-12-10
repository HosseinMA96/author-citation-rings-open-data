# f18 design figures: results log

Run `f18_design_20261126_01` (laptop). Reads f03, f05, f06 and the run records of the post hoc VM runs (f17 through its
redacted record). Outputs `fig_flow.pdf` and `fig_timeline.pdf` (copied to `paper/figures/`).

- Flow: 877,590 ORCID iDs with at least five biomedical publications in W → 859,157 with a publication in 2019–2023
  (18,433 without) → 800,996 eligible (58,161 with fewer than 20 non-self, non-co-author citing works) → 793,299 in the
  primary population (7,697 with a retraction by 31 January 2024) → 2,419 with a later retraction (0.305%).
- Timeline (UTC): specification frozen 18:43:04 (true UTC, f04 log); score run 18:43:21; evaluation run 18:54:42 (VM
  clock); first post hoc run 19:00:51; first push to the public repository 21:24:18 (GitHub server time, repository
  activity API); last post hoc run 05:49:17 on 27 November (f17). The analysis panel is drawn in order, not to scale.
- A test copy of the script (outside the project tree, without f17) was used to check the layout; it wrote no record.

## f18_design_20261126_02: superseded for flow; still cited for timeline
As `_01` (superseded) with the evaluation run labelled "first to link scores to outcome labels" instead of "first to
read the outcome labels": f03 had counted labels per author before the specification (sixth review).

## f18_design_20261128_01: cited for flow
Layout-only submission correction from the same inputs: the exclusion explicitly says "fewer than 20 non-self,
non-co-author citing works in 2014--2023". Larger type and full-width placement improve readability.
PNG inspected; only `fig_flow.pdf` copied to `paper/figures/`. All population counts and timeline events are unchanged.
Generated locally with the existing conda `agents` environment; no VM or underlying data was touched.

## f18_design_20261209_01: cited for timeline (2026-12-09 UTC; supersedes `_20261126_02` for the timeline)
A review pasted by the author on 2026-12-08 found that the timeline names the wrong last post hoc run: it showed f17
(27 November, 05:49:17), but later VM runs are reported in the paper. The script's list of post hoc runs, written on
26-27 November, had not been extended when the later rounds ran. In order, the VM post hoc runs after f17 are
`f19_informative_20261126_01` (27 November 08:08:47; Table S12b), `f20_posctrl_20261127_01` (27 November 20:19:41;
positive control in Table S7) and `f21_screenpair_20261128_01`/`_02` (28 November 06:45:25 and 06:46:07; paired
journal-risk minus R precision, Results "Screening value"; `_02` is cited and gave the same values as `_01`). The
reviewer saw f19 and f20 in the public repository, last pushed on 27 November before f21 ran, and asked for 20:19:41.
f21 is later and its result is in the paper, so the last post hoc run drawn is `f21_screenpair_20261128_02`.
- Change: f19, f20 and f21 `_02` added to `POSTHOC`; new guard: the last post hoc run drawn must equal the latest start
  time among the VM run records outside f03-f06. Those folders hold the pre-freeze test runs, the score run, the
  evaluation and its reproduction check `f06_eval_20261128_01` (28 November 07:19:18, an unchanged re-run of the
  pre-specified evaluation, not a post hoc analysis), none of which is drawn as a post hoc run.
- Output: the timeline's only change is the last event, "27 Nov 05:49:17" to "28 Nov 06:46:07" (pdftotext diff). The
  flow figure is byte-identical (PNG) to `_20261128_01`, which stays cited for the flow and was not copied again.
- Layout checked first with a copy outside the project tree (no record). Laptop, conda `agents` environment (Python
  3.13.18, matplotlib 3.11.1), script SHA-256 in `run.json`. `fig_timeline.pdf` copied to `paper/figures/`.
