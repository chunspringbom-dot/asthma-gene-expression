# SERPINB2 response after one week of fluticasone in GSE4302

This reanalysis complements the [earlier cross-sectional ACQ and severity analyses](../2026-12-01-serpinb2/README.md). The [severity review](../../docs/research/2026-12-02-severity-comparability.md) explains why the three severity strata cannot be harmonized for this trial.

## Results

| Arm | Complete pairs | Mean baseline log2 signal | Mean week-one log2 signal | Mean within-person change | Geometric mean fold change |
|---|---:|---:|---:|---:|---:|
| Fluticasone | 19 | 8.859 | 7.536 | −1.324 | 0.400 |
| Placebo | 13 | 8.466 | 8.674 | +0.208 | 1.155 |

The difference in mean changes (fluticasone minus placebo) was **−1.532 log2 units** (95% Welch CI −2.191 to −0.872, two-sided p = 0.00004796). Back-transformation gives a ratio of geometric mean fold changes of **0.346** (95% CI 0.219 to 0.546), or a 65.4% smaller fold change relative to placebo. The outcome is the airway epithelial SERPINB2 microarray signal. This dataset's expression matrix provides no linked individual change in FEV1 or ACQ for testing clinical response.

## Methods and reproducibility

The input is the GEO GSE4302 processed GPL570 series matrix (RMA values on the log2 scale). We used probe 204614_at, the probe identified as SERPINB2 by the original paper. We matched baseline titles ending in SAGEA and week-one titles ending in SAGEA2 by their shared numeric prefix, ignoring letter case, and assigned arms from the GEO follow-up sample characteristics. The GEO identifiers in the metadata and expression table agreed. All 32 follow-up specimens had a unique matching baseline. Ten of the original 42 asthma participants were outside this complete-pair analysis. The participant-level endpoint was week one minus baseline, with a Welch two-sample comparison of these differences. Scope is the trial completers.

Download the [series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4302/matrix/GSE4302_series_matrix.txt.gz). The compressed file analyzed had SHA-256 `f272ffcb8be48eab4049945b633730f8efc22519330ce97c258bf56654e06cdc`. Run the following with Python and SciPy installed.

```bash
python analyze.py GSE4302_series_matrix.txt.gz pairs.csv
```

## Prior work

Woodruff et al. reported downregulation of SERPINB2 with corticosteroid treatment in this same experiment in 2007. This is an independent reanalysis of the same public data, which agrees with the reported direction and displays a reproducible single-probe effect estimate and uncertainty interval. The project's two-cohort ACQ work addresses a separate question about recent control and variation with severity.

### Clinical follow-up in the original trial

Woodruff et al. (2007) reported that a larger decrease in qPCR-measured SERPINB2 expression was associated with a larger increase in FEV₁ within the fluticasone arm. Expression change was calculated as week one minus baseline.

| FEV₁ follow-up | Pearson r | Reported p |
|---|---:|---:|
| Week 4 | −0.62 | 0.010 |
| Week 8 | −0.65 | 0.009 |

The same Results section (p. 15860) also reports that higher baseline qPCR SERPINB2 expression correlated with greater four-week FEV₁ improvement in the fluticasone arm (r = +0.53, p = 0.027). The main-text values were checked on December 16 against an accessible [copy of the original article](https://www.researchgate.net/publication/5946906_Genome-wide_profiling_identifies_epithelial_cell_genes_associated_with_asthma_and_with_treatment_response_to_corticosteroids). These are published within-arm correlations from the same trial, not results calculated here. Our paired microarray table contains expression and treatment assignment. It lacks linked participant-level FEV₁ and ACQ measurements, so we could not recalculate the FEV₁ correlations or test the association with symptom improvement. Access to the original supplement could not be verified during this review. The published correlations alone do not establish a validated predictive biomarker or differential treatment benefit. See the [December 16 consistency audit](../../docs/research/2026-12-16-research-consistency-audit.md).

[Original publication](https://doi.org/10.1073/pnas.0707413104) · [GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4302) · [Pair table](pairs.csv) · [Analysis script](analyze.py)
