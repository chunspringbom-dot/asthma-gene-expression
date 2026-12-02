"""Run with Python, NumPy and SciPy. Input is the committed patients.csv."""
import csv
from pathlib import Path
import numpy as np
from scipy.stats import rankdata

def correlation(x, y):
    return np.corrcoef(x, y)[0, 1]

def centered_ranks(values, severity):
    ranks = rankdata(values)
    for label in np.unique(severity):
        group = severity == label
        ranks[group] -= ranks[group].mean()
    return ranks

def estimates(x, y, severity):
    pooled = correlation(rankdata(x), rankdata(y))
    adjusted = correlation(centered_ranks(x, severity), centered_ranks(y, severity))
    return pooled, adjusted, adjusted - pooled

def main():
    path = Path(__file__).resolve().parent / "patients.csv"
    with path.open() as source:
        rows = [r for r in csv.DictReader(source) if r["series"] == "GSE89809"]
    severity = np.array([r["severity"] for r in rows])
    x = np.array([float(r["ACQ"]) for r in rows])
    y = np.array([float(r["SERPINB2_log2"]) for r in rows])
    groups = [np.flatnonzero(severity == g) for g in ("Mild", "Moderate", "Severe")]
    for group in groups:
        print(severity[group[0]], len(group), np.median(x[group]), np.median(y[group]),
              correlation(rankdata(x[group]), rankdata(y[group])))
    rng = np.random.default_rng(20261202)
    draws = []
    for _ in range(10000):
        idx = np.concatenate([rng.choice(g, len(g), replace=True) for g in groups])
        draws.append(estimates(x[idx], y[idx], severity[idx]))
    print("Pooled, severity-adjusted, adjusted minus pooled")
    print(estimates(x, y, severity))
    print(np.percentile(draws, [2.5, 97.5], axis=0))

if __name__ == "__main__":
    main()
