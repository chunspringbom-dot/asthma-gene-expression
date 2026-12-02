# Does the pooled ACQ–SERPINB2 association persist after accounting for severity?

## December 2 exploratory follow-up

The original GSE89809 analysis found a negative rank correlation across 38 asthma brushing samples and a near-zero estimate in its 11 severe cases. Restriction changes both the patients and the sample size. This follow-up keeps all 38 observations and asks how the estimate changes when differences in mean ranks between the three recorded severity groups are removed.

| Recorded severity | n | Median ACQ | Median SERPINB2 (processed log2 signal) | Within-group Spearman correlation |
|---|---:|---:|---:|---:|
| Mild | 14 | 0.655 | 5.853 | +0.425 |
| Moderate | 13 | 1.286 | 5.590 | −0.669 |
| Severe | 11 | 2.714 | 3.746 | −0.032 |

| Estimate using the same 38 samples | Value | 95% stratified bootstrap interval |
|---|---:|---:|
| Pooled Spearman correlation | −0.536 | −0.709 to −0.322 |
| Correlation of severity-centered ranks | −0.310 | −0.569 to +0.022 |
| Change (adjusted minus pooled) | +0.226 | +0.078 to +0.438 |

**Method.** Rank ACQ and expression separately over all 38 records, assigning average ranks to ties. Subtract the corresponding severity-group mean rank from each patient's two ranks. Correlate the two residuals. For uncertainty, resample paired records within each severity group, preserving group sizes, and recompute all statistics and their paired difference in each of 10,000 draws. The percentile intervals condition on the observed group sizes. The original report resampled the full cohort without stratification, so its pooled interval differs slightly. The group-specific correlations rank values within each group and are descriptive.

**Interpretation.** The pooled association weakened after accounting for severity-group rank differences. The adjusted estimate remained negative and its interval included zero. The small groups had different observed signs. This comparison supports a contribution from group composition to the pooled pattern but cannot isolate severity, corticosteroid exposure, or a biological mechanism. The severe biopsy cohort has only one severity category and cannot independently validate this adjustment. The same data informed the choice of gene and follow-up question.

**Prior work and contribution.** The original investigators reported epithelial SERPINB2 differences in mild asthma and confirmed differential expression using qPCR. This capstone asks how a within-asthma association with ACQ changes across analyses of those public observations. This is a secondary analysis. The student requested a deeper investigation before presentation work. AI selected and implemented this particular sensitivity check. Student interpretation and independent source verification are pending.

[Original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805998/) · [Source series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809) · [Input table](patients.csv) · [Analysis script](severity_check.py)

Run `python severity_check.py` with NumPy and SciPy installed and the committed input table alongside the script.
