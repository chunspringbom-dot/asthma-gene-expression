# Does one brushing record drive the change in correlation?

In GSE89809, centering ranks by recorded severity weakened the negative ACQ–SERPINB2 association in **38 of 38 omissions (100%)**. Neither correlation changed sign. The smallest reduction in magnitude was 0.1996 after omitting GSM2389891.

| Statistic | All 38 | Minimum | Median | Maximum | Sign reversals |
|---|---:|---:|---:|---:|---:|
| Pooled Spearman | −0.5357 | −0.5700 | −0.5338 | −0.5014 | 0 |
| Severity-centered | −0.3097 | −0.3637 | −0.3081 | −0.2460 | 0 |
| Centered minus pooled | +0.2260 | +0.1996 | +0.2211 | +0.2696 | 0 |

[Each omission](iterations.csv) · [Summary](summary.csv) · [Python script](sensitivity.py)

![Both correlations remain negative across 38 omissions](correlations.svg)

![The difference stays positive with the largest increase at row 24](attenuation.svg)

## Reading the rows

Each point represents the 37 records left after excluding the listed sample. The ACQ and expression columns describe the omitted record. Shifts equal the recalculated statistic minus its full-sample value. For each metric, the label marks the largest absolute shift.

| Metric | Omitted sample | Group | New estimate | Signed shift |
|---|---|---|---:|---:|
| Pooled | GSM2389950 | Severe | −0.5700 | −0.0343 |
| Centered | GSM2389931 | Moderate | −0.2460 | +0.0637 |
| Difference | GSM2389928 | Moderate | +0.2696 | +0.0436 |

These rankings describe influence. All samples remain in the primary estimate.

## Reproduction and checks

From the repository root run `python results/2026-12-15-serpinb2-sensitivity/sensitivity.py`. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The script rewrites both CSVs and both SVGs here.

1. Filter the committed [patient table](../2026-12-01-serpinb2/patients.csv) to GSE89809. Check 38 distinct sample accessions, finite paired values and 14 mild, 13 moderate and 11 severe records. Preserve recorded precision.
2. Reuse the [original estimator](../2026-12-01-serpinb2/severity_check.py) on all records and after each single deletion. Rank ACQ and log₂ SERPINB2 across the retained sample, averaging ties. Correlate the two rank vectors. Subtract each severity group's mean from each set of pooled ranks and correlate the residuals. Recompute ranks and means every time.
3. Count attenuation when |centered| < |pooled|. Report centered minus pooled separately. Here both correlations stay negative, so that difference equals the reduction in magnitude. Compare each sign with its full-sample sign.
4. Cross-check all 39 estimates against SciPy Spearman and least-squares residuals from severity indicators (absolute tolerance 1e-12). The original script also reproduced the [stratified bootstrap intervals](../2026-12-01-serpinb2/severity-check.md). Two consecutive sensitivity runs produced identical CSV and SVG checksums.

## Limits

The overlapping subsets test sensitivity to deleting one record. Their range is not a confidence interval. The full-sample centered 95% bootstrap interval (−0.569 to +0.022) includes zero. Severity centering cannot establish causality or eliminate all confounding. ACQ version and timing remain unresolved. This audit starts from the committed table without re-extracting GEO data or verifying unique individuals beyond sample IDs. It provides no external replication, clinical prediction or biomarker validation.

AI assisted with coding, execution, checks, figures and documentation. Student interpretation is pending.
