# Airway SERPINB2, asthma control and corticosteroid response

## Research focus

How does the cross-sectional association between airway SERPINB2 and ACQ vary with severity and recorded inhaled corticosteroid exposure, and what does longitudinal evidence show about SERPINB2 after corticosteroid treatment?

## Prior work checked on December 2, 2026

Targeted searches of indexed publications and GEO used SERPINB2 with ACQ, Asthma Control Questionnaire, asthma control, fluticasone, corticosteroid response, FEV1, and the two study accessions. The broad gene–drug question has direct precedent. A 2022 study also included SERPINB2 in a four-gene asthma-control model. The search did not identify an exact duplicate of the two-cohort continuous ACQ analysis with a within-brushing severity adjustment. This was a targeted search and does not establish priority.

## Published treatment response

Woodruff et al. (2007) used repeated bronchial brushings following randomization to fluticasone or placebo. GSE4302 describes 32 trial completers and a one-week repeat brushing. In the fluticasone group, baseline SERPINB2 expression correlated with four-week improvement in FEV1 (r = +0.53, P = 0.027). The one-week change in SERPINB2 correlated with four-week (r = −0.62, P = 0.01) and eight-week (r = −0.65, P = 0.009) improvement in FEV1. These are published gene-specific qPCR results, not estimates recomputed in this project. The within-treatment correlations do not establish a clinically validated individual prediction rule.

## Project exposure audit

Counts from clinical.csv using recorded dose greater than zero:

| GSE89809 asthma severity | Included | Inhaled steroid | Oral steroid |
|---|---:|---:|---:|
| Mild | 14 | 1 | 0 |
| Moderate | 13 | 13 | 0 |
| Severe | 11 | 11 | 3 |

The repository's prior ACQ–SERPINB2 correlations were −0.56 among 25 positive-ICS-dose records and +0.35 among 13 zero-dose records. All 13 zero-dose records are mild. These cross-sectional groups cannot separate medication effects from severity or classify clinical responders. GSE143303 supplies an independent severe biopsy comparison for ACQ. Its committed clinical table lacks paired treatment outcomes.

## Next reproducible comparison

Use GSE4302 as a separate replication arm. Verify patient IDs, treatment arm, visit, probe annotation, and the number of complete pairs. Estimate the treatment-minus-placebo difference in mean within-person change in log2 SERPINB2 from baseline to one week, with an uncertainty interval. Keep the qPCR–FEV1 correlations attributed to the paper unless linked individual clinical outcomes are available. Keep the two ACQ cohorts separate. The replication arm is proposed and no new GSE4302 estimate has been produced here.

[Woodruff et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2000427/) · [GSE4302](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4302) · [Four-gene model](https://pmc.ncbi.nlm.nih.gov/articles/PMC9368761/) · [Singhania et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805998/) · [Clinical table](../../results/2026-12-01-serpinb2/clinical.csv) · [Severity analysis](../../results/2026-12-01-serpinb2/severity-check.md)
