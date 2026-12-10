# Project F experiments: index and where every record lives

| Folder | Step | Runs cited in the paper | Notebook |
|---|---|---|---|
| `f03_authors/` | ORCID identities from OpenCitations Meta; coverage; identity checks; label counts | `f03_authors_20261126_01` | `RESULTS_LOG.md` |
| `f04_spec/` | Freezing record of `../SPEC.md` (hash) | – | `RESULTS_LOG.md` |
| `f05_scores/` | Score library, unit test against brute force, frozen scores | `f05_scores_20261126_01` | `RESULTS_LOG.md` |
| `f06_eval/` | Pre-specified evaluation (first run to link scores to post-T0 labels; f03 had counted labels per author) | `f06_eval_20261126_02` | `RESULTS_LOG.md` |
| `f07_posthoc/` | **Post hoc** round 1 (`../POSTHOC.md`): citation-volume strata, profiles, size-free pact rate | `f07_posthoc_20261126_01` | `RESULTS_LOG.md` |
| `f08_figures/` | Paper figures from run records; latest screening legend says author-level signals | `f08_fig_20261126_07`, `f08_fig_20261128_02` | `RESULTS_LOG.md` |
| `f09_posthoc2/` | **Post hoc** round 2 (`../POSTHOC.md`): journal-clustered intervals, finer strata, positive control, screening for the referencing/peer-review class, top pact-count authors | `f09_posthoc2_20261126_02` | `RESULTS_LOG.md` |
| `f10_names/` | **Post hoc** P9: what S1 counts as outside citation (name matching on a 1-in-400 sample; names on the VM only) | `f10_names_20261126_01` | `RESULTS_LOG.md` |
| `f11_coverage/` | **Post hoc** P10: the 2021–2022 ORCID dip (Meta by publisher on the VM; Crossref comparison on the laptop) | `f11_cov_20261126_01`, `f11_crossref_20261126_02` | `RESULTS_LOG.md` |
| `f13_posthoc3/` | **Post hoc** round 3: outcome classes under the adjusted strata with class ratios, flag precision, tie-breaking audit; ORCID share of biomedical author positions in W (laptop) | `f13_posthoc3_20261126_02`, `f13_desc_20261126_01` | `RESULTS_LOG.md` |
| `f14_class3/` | **Post hoc** round 4: outcome class 3 as specified (a deviation in the evaluation code), shared retraction events | `f14_class3_20261126_01` | `RESULTS_LOG.md` |
| `f15_pubclusters/` | **Post hoc** round 4 addendum: intervals from resampling clusters of authors linked by shared later-retracted publications | `f15_pubclusters_20261126_01` | `RESULTS_LOG.md` |
| `f16_randties/` | **Post hoc** round 5: adjusted strata with random decile ties as main values; class ratios for every exposure | `f16_randties_20261126_01` | `RESULTS_LOG.md` |
| `f17_attribution/` | **Post hoc** round 6: P18 the Frontiers 2025 network retractions (attachment, ranks of attached authors); P19 later retractions re-attributed through Crossref ORCID iDs, estimates re-computed (VM; Crossref API) | `f17_attribution_20261126_01` | `RESULTS_LOG.md` |
| `f19_informative/` | **Post hoc** round 7 (reporting only): informative strata and their positives for outcome class 3 as specified (VM) | `f19_informative_20261126_01` | `RESULTS_LOG.md` |
| `f20_posctrl/` | **Post hoc** round 8 (reporting only): positive control with outcome class 3 as specified (VM) | `f20_posctrl_20261127_01` | `RESULTS_LOG.md` |
| `f21_screenpair/` | **Post hoc** P22: paired J-minus-R precision, exact reproduction of original A5 marginals and primary paired comparison (F VM; the last post hoc run) | `f21_screenpair_20261128_02` | `RESULTS_LOG.md` (written 2026-12-09 from the records) |
| `f18_design/` | Design figures from run records: population flow and timeline of data and analysis steps (laptop) | flow `f18_design_20261128_01`; timeline `f18_design_20261209_01` | `RESULTS_LOG.md` |
| `f12_tables/` | Supplementary tables S1–S13 from run records (laptop) | `f12_tables_20261127_01` | `RESULTS_LOG.md` |

Runs not cited (failed, test or superseded) are listed with the reason in `../REPRODUCE.md` §5; superseded figure and table runs
carry a `SUPERSEDED.txt`.
Submission reproduction check `f06_eval_20261128_01` matches the original evaluation's 13 result groups exactly and
both CSVs byte-for-byte; see `f06_eval/RESULTS_LOG.md`. It does not replace the corrected class-3 runs.

| Record | Where |
|---|---|
| Lab notebook | `<exp>/RESULTS_LOG.md` |
| Per-run config, script and `common.py` hashes, counts | `<exp>/runs/<run_id>/run.json` |
| Per-run checksums | `<exp>/runs/<run_id>/SHA256SUMS` |
| Run stdout | `<exp>/runs/<run_id>/stdout.log` |
| Per-author tables (identities, frozen scores) | VM disk `~/f/data/work/` only; never published |
| Raw inputs | VM `~/c/data/raw/` (Meta dump), `~/c/data/work/` (graph tables), `~/d/data/` (Paper D tables, Retraction Watch, PubMed) |
| VM billing events | `../vm/sessions.log` (laptop clock, 1 h behind UTC) |

`common.py` is identical in every folder (same SHA-256). Scripts refuse to overwrite an existing run folder.
