"""P22: paired precision differences using the frozen scores and the original f06 A5 resamples.

Usage: python f21_screenpair.py RUN_ID F05_RUN F06_RUN
Only aggregate results are written. No scoring or outcome-class mapping is changed.
"""
import json
import sys
import zlib
from multiprocessing import Pool

import numpy as np

from common import D_WORK, F_DATA, F_ROOT, Run, duck, sha256

SPEC_SHA = "07200ecb9affa9f2bee88b68becba9ad81900d2cfcc1fc759ba814ced61ca3ec"
SEED, NB, KS = 20261126, 1000, (1000, 10000)
F05, F06 = sys.argv[2:4]
run = Run(sys.argv[1], __file__, {
    "f05_run": F05, "f06_run": F06, "seed": SEED, "n_boot": NB, "ks": KS,
    "posthoc_sha256": sha256(F_ROOT / "POSTHOC.md"),
})
score_record = json.loads((F_ROOT / "experiments/f05_scores/runs" / F05 / "run.json").read_text())
reference = json.loads((F_ROOT / "experiments/f06_eval/runs" / F06 / "run.json").read_text())["results"]["A5_screening"]
score_file = F_DATA / "f05" / F05 / "scores.parquet"
assert sha256(F_ROOT / "SPEC.md") == SPEC_SHA
assert sha256(score_file) == score_record["results"]["scores_frozen"]["sha256"]
run.log("frozen_spec_and_scores_verified", True)

con = duck(memory="40GB")
d = con.execute(
    f"SELECT aid, s1_recip_nc, J_0, r_score FROM read_parquet('{score_file}') "
    "WHERE eligible AND NOT prior_0 ORDER BY aid"
).df()
con.execute(f"""CREATE TABLE lab AS
    SELECT ri.iid, min(r.notice_date) AS first_notice
    FROM read_parquet('{D_WORK / 'rw_iid_d05_match_20261101_02.parquet'}') ri
    JOIN read_parquet('{D_WORK / 'rw_papers_d02_rw_20261101_01.parquet'}') r USING (key)
    WHERE NOT coalesce(r.reinstated, false) GROUP BY 1""")
positive_ids = con.execute(f"""SELECT DISTINCT s.aid
    FROM read_parquet('{F_DATA / 'orcid_slots.parquet'}') s JOIN lab USING (iid)
    WHERE first_notice > TIMESTAMP '2024-01-31' AND first_notice <= TIMESTAMP '2026-10-30'""").fetchnumpy()["aid"]
y = np.isin(d.aid.to_numpy(), positive_ids).astype(np.int64)
assert len(d) == reference["n"] and int(y.sum()) == reference["positives"]
run.log("population", {"authors": len(d), "positives": int(y.sum())})


def rank_order(values):
    values = np.nan_to_num(values.astype(float), nan=-np.inf)
    ties = np.random.default_rng(SEED).random(len(values))
    return np.lexsort((ties, -values))


ranks = {name: rank_order(d[column].to_numpy())
         for name, column in (("s1_recip_nc", "s1_recip_nc"), ("journal_J", "J_0"), ("r_score", "r_score"))}


def precision(ys, weights):
    cw = np.cumsum(weights, dtype=np.int64)
    cy = np.cumsum(weights * ys, dtype=np.int64)
    out = {}
    for k in KS:
        index = min(np.searchsorted(cw, k), len(cw) - 1)
        out[k] = float(cy[index] / cw[index])
    return out


def bootstrap(seeds):
    out = []
    for seed in seeds:
        weights = np.random.default_rng(seed).poisson(1.0, len(y)).astype(np.int64)
        out.append({name: precision(y[order], weights[order]) for name, order in ranks.items()})
    return out


point = {name: precision(y[order], np.ones(len(y), np.int64)) for name, order in ranks.items()}
seeds = np.random.SeedSequence([SEED, zlib.crc32(b"A5")]).generate_state(NB)
with Pool(8) as pool:
    boots = [sample for chunk in pool.map(bootstrap, [seeds[i::8] for i in range(8)]) for sample in chunk]


def interval(values, estimate):
    return {"point": float(estimate), "lo": float(np.quantile(values, .025)),
            "hi": float(np.quantile(values, .975))}


marginals = {
    name: {f"prec@{k}": interval([sample[name][k] for sample in boots], point[name][k]) for k in KS}
    for name in ranks
}
for name, metrics in marginals.items():
    for metric, estimate in metrics.items():
        for field, value in estimate.items():
            np.testing.assert_allclose(value, reference[name][metric][field], rtol=0, atol=1e-15)
original_pair = interval(
    [sample["s1_recip_nc"][1000] - sample["journal_J"][1000] for sample in boots],
    point["s1_recip_nc"][1000] - point["journal_J"][1000],
)
for field, value in original_pair.items():
    np.testing.assert_allclose(
        value, reference["primary_comparison_prec@1000_s1_minus_J"][field], rtol=0, atol=1e-15
    )
run.log("original_A5_reproduced", {"marginals": marginals, "s1_minus_J_at_1000": original_pair})
run.log("P22_J_minus_R", {
    f"prec@{k}": interval([sample["journal_J"][k] - sample["r_score"][k] for sample in boots],
                         point["journal_J"][k] - point["r_score"][k])
    for k in KS
})
run.finish()
