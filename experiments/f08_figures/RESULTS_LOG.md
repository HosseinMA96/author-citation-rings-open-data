# F8 figures: lab notebook

Script `f08_figures.py` reads run records only (f03, f06, f07) and runs on the laptop (Matplotlib 3.11.1, conda env
`agents`; fonts embedded as TrueType, PDF font type 42). Palette: blue #2a78d6 / orange #eb6834 for strata (Fig. 1 left)
and for signals vs baselines (Fig. 2); green / purple / dark grey with distinct markers for S1 / S5 / R2 (Fig. 1 right).

- f08_fig_20261126_01: superseded (log-axis minor tick labels overlapped; legends over data points).
- f08_fig_20261126_02: superseded (Fig. 1 right-panel legend over the first row, x label clipped, colour meaning differed
  between the two panels; Fig. 3 y label clipped).
- f08_fig_20261126_03: superseded (Fig. 1 right-panel x label and legend clipped at the right edge).
- **f08_fig_20261126_04**: the paper figures (`paper/figures/fig1_forest.pdf`, `fig2_screening.pdf`,
  `fig3_orcid_coverage.pdf`), PNGs inspected. Values identical in all four runs; only layout changed.

## f08_fig_20261126_05: superseded
Fig 1 (right), "Other misconduct": outcome class 3 as specified (`f14_class3_20261126_01`) instead of the first-coded
class; all other panels and figures unchanged. `_04` superseded.

## f08_fig_20261126_06: superseded by `_07`
Post hoc squares of Fig 1 (left) from the citation-volume strata with random decile ties (`f13_posthoc3_20261126_02`,
P12c), the main adjusted values since round 5; everything else as `_05`.

## f08_fig_20261126_07: superseded by f08_fig_20261128_01
As `_06`, but in Fig. 5 (screening) the rank average of S1 and journal risk is drawn as a hybrid (purple diamond), not
as a citation signal: at k = 1,000 its lift (5.58) exceeds that of journal risk alone (5.25). Values unchanged.

## f08_fig_20261128_01: cited
Layout-only submission corrections from the same f03, f06, f07, f14 and f13 records. Screening labels now name S2
(all-work reciprocity), S4 (citing-author concentration) and S6 (co-author citation); S3 at the top 1,000 is labelled
"0 events", verified against the recorded zero precision. The taller layout separates rows. PNG inspected; only
`fig2_screening.pdf` copied to `paper/figures/`. Forest and coverage figures remain numerically unchanged.
Run completed using the existing conda `agents` environment; system Python lacks Matplotlib. No data analysis rerun.

## f08_fig_20261128_02: current screening figure
Legend-only change: blue rankings are labelled "author-level signals", not "citation signals", because S8 counts
publications. Uses the same five upstream records as `_01`; scientific inputs and estimates are unchanged.
Only `fig2_screening.pdf` is copied into the manuscript figures; forest and coverage remain from their prior runs.
Run completed in 1.9 seconds; stdout and checksums retained.
