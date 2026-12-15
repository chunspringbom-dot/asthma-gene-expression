"""Single-deletion audit. Run with Python, NumPy, SciPy and Matplotlib."""
import csv
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import spearmanr, rankdata

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent / "2026-12-01-serpinb2"
sys.path.insert(0, str(SOURCE))
from severity_check import estimates


def write(name, header, rows):
    with (OUT / name).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def check(x, y, groups):
    result = estimates(x, y, groups)
    # Independent calculation via regression on the three group indicators.
    design = (groups[:, None] == np.unique(groups)).astype(float)
    ranks = rankdata(np.column_stack((x, y)), axis=0)
    residuals = ranks - design @ np.linalg.lstsq(design, ranks, rcond=None)[0]
    a = spearmanr(x, y).statistic
    b = np.corrcoef(residuals.T)[0, 1]
    np.testing.assert_allclose(result, [a, b, b-a], atol=1e-12, rtol=0)
    return result


def plot(values, base, ids, delta):
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "GSE89809",
                         "font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    i = np.arange(1, len(ids)+1)
    for start, end, label in [(1,14,"Mild"), (15,27,"Moderate"), (28,38,"Severe")]:
        ax.axvspan(start-.5, end+.5, color="#ecf2f7" if start != 15 else "#fafafa")
        ax.text((start+end)/2, .94, label, transform=ax.get_xaxis_transform(), ha="center")
    for k, name, color in [(2,"Centered minus pooled","#703e95")] if delta else [
            (0,"Pooled","#174e85"), (1,"Severity-centered","#007769")]:
        ax.axhline(base[k], color=color, ls="--", lw=1.1)
        ax.scatter(i, values[:,k], color=color, label=name, s=32)
        j = np.argmax(abs(values[:,k]-base[k]))
        ax.annotate(ids[j], (i[j], values[j,k]), xytext=(0,-16 if k == 0 else 10), ha="center",
                    textcoords="offset points", color=color)
    ax.set(xlim=(.5,38.5), ylim=(.12,.33) if delta else (-.64,-.14),
           xticks=[1,5,10,14,18,23,27,32,38], xlabel="Omitted row",
           ylabel="Difference in correlations" if delta else "Correlation")
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title("GSE89809   /   " + ("Attenuation by omission" if delta else "ACQ and SERPINB2 by omission"),
                 loc="left", weight="bold", fontsize=15, pad=15)
    ax.legend(loc="lower left", ncol=2, frameon=False)
    fig.text(.99,.01,"Dashed lines = all 38 records", ha="right", fontsize=8)
    fig.savefig(OUT / ("attenuation.svg" if delta else "correlations.svg"), metadata={"Date":None})
    plt.close(fig)


def main():
    with (SOURCE / "patients.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r["series"] == "GSE89809"]
    rows.sort(key=lambda r: (r["severity"], r["sample"]))
    ids = [r["sample"] for r in rows]
    g = np.array([r["severity"] for r in rows])
    x, y = [np.array([float(r[key]) for r in rows]) for key in ("ACQ","SERPINB2_log2")]
    if len(set(ids)) != 38 or Counter(g) != dict(Mild=14, Moderate=13, Severe=11) or not np.isfinite([x,y]).all():
        raise ValueError("Check sample IDs, group counts and missing values")
    base = np.array(check(x,y,g))
    np.testing.assert_allclose(base, [-.536,-.310,.226], atol=.0005, rtol=0)
    values = []
    for sample in ids:
        keep = np.array(ids) != sample
        values.append(check(x[keep],y[keep],g[keep]))
    values = np.array(values)
    atten = abs(values[:,1]) < abs(values[:,0])
    flips = values * base < 0
    shifts = values - base
    names = ["pooled","centered","difference"]
    write("iterations.csv", ["row","omitted_sample","severity","omitted_ACQ","omitted_SERPINB2_log2","n"] +
          names + ["attenuated"] + [n+"_reversal" for n in names] + [n+"_shift" for n in names],
          ([i+1,s,g[i],x[i],y[i],37,*values[i],atten[i],*flips[i],*shifts[i]] for i,s in enumerate(ids)))
    summary = []
    for k, name in enumerate(names):
        v = values[:,k]
        j = np.argmax(abs(shifts[:,k]))
        summary.append([name,base[k],len(v),min(v),np.median(v),max(v),flips[:,k].sum(),
                        ids[j],shifts[j,k],atten.sum(),100*atten.mean()])
    write("summary.csv", ["metric","baseline","runs","min","median","max","sign_reversals",
                          "largest_abs_shift_sample","signed_shift","attenuated_runs","attenuated_pct"],summary)
    for delta in (False,True):
        plot(values,base,ids,delta)


if __name__ == "__main__":
    main()
