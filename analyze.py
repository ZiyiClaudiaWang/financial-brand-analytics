"""Reconstruct the team's unweighted generation comparisons from grouped counts."""
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, ttest_ind_from_stats

ROOT = Path(__file__).resolve().parent
GROUPS = ["Gen Z", "Millennials", "Gen X", "Baby Boomers"]


def measures(row):
    """Each tuple holds a denominator, positive count and optional negative count."""
    for field in ("Awareness", "Ever_used", "Current_use"):
        yield field, row[field + "_base"], row[field + "_yes_n"], None
    yield "MOST", row.Preference_base, row.MOST_n, None
    yield "LEAST", row.Preference_base, row.LEAST_n, None
    yield "Overall_net_preference", row.Preference_base, row.MOST_n, row.LEAST_n
    yield "Conditional_net_preference", row.Aware_preference_base, row.Aware_MOST_n, row.Aware_LEAST_n
    yield "Aware_preference_salience", row.Aware_preference_base, row.Aware_MOST_n + row.Aware_LEAST_n, None


def compare(a, b):
    n, pos, neg = a
    m, other, loss = b
    if min(n, m) < 30:
        return np.nan
    if neg is None:
        return fisher_exact([[pos, n - pos], [other, m - other]]).pvalue

    def summary(size, yes, no):
        # For scores in {-1, 0, 1}, the sum of squares equals yes + no.
        mean = (yes - no) / size
        sd = np.sqrt((yes + no - size * mean**2) / (size - 1))
        return mean, sd, size

    return ttest_ind_from_stats(*summary(*a), *summary(*b), equal_var=False).pvalue


def scan(counts):
    if counts.duplicated(["brand", "Group"]).any():
        raise ValueError("Expected one row per brand and generation")
    rows = []
    for brand, block in counts.groupby("brand"):
        block = block.set_index("Group").loc[GROUPS]
        by_group = {g: {k: (n, y, z) for k, n, y, z in measures(r)}
                    for g, r in block.iterrows()}
        for first, second in combinations(GROUPS, 2):
            for metric, a in by_group[first].items():
                b = by_group[second][metric]
                rates = [100 * (y - (z or 0)) / n for n, y, z in (a, b)]
                rows.append([brand, metric, first, second, *rates, rates[0] - rates[1], compare(a, b)])
    out = pd.DataFrame(rows, columns=["brand", "metric", "first", "second", "first_pct",
                                     "second_pct", "gap_pp", "p"])
    # Reserve every planned slot in the Holm family, including small-base pairs.
    ordered = out.p.fillna(1).sort_values()
    out["holm_p"] = (ordered * np.arange(len(out), 0, -1)).cummax().clip(upper=1)
    out.loc[out.p.isna(), "holm_p"] = np.nan
    out["priority"] = (out.holm_p < .05) & (out.gap_pp.abs() >= 10)
    return out


if __name__ == "__main__":
    results = scan(pd.read_csv(ROOT / "inputs/counts.csv"))
    focus = results[results.priority].sort_values("gap_pp", key=abs, ascending=False)
    (ROOT / "outputs").mkdir(exist_ok=True)
    focus.to_csv(ROOT / "outputs/priority.csv", index=False, float_format="%.8g")
    print(f"{len(results)} planned, {results.p.count()} tested, {(results.holm_p < .05).sum()} significant")
    print(f"{len(focus)} priority gaps across {focus.brand.nunique()} brands")
