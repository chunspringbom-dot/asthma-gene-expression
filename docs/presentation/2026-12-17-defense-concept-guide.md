# Final defense guide — concepts and evidence (December 17, 2026)

This AI-assisted study guide is not a student-authored reflection. Use it to prepare the final report and defense. All numerical examples below refer to committed project results unless explicitly labeled as hypothetical.

## Research depth and attribution

Emphasize the evolution from clinical heterogeneity to an exploratory SERPINB2 question, the decision to consider severity, the distinction between pooled and centered estimates, single-deletion robustness, uncertain cross-cohort generalization, and the alternative explanation of corticosteroid exposure. The student proposed research directions and interpreted evidence through guided discussion; AI implemented analyses and assisted with verification and documentation. Do not claim independent coding, first discovery, a validated clinical biomarker, or new clinical correlations.

## Concepts to defend

| Concept | Meaning and application | Common mistake |
|---|---|---|
| Gene expression | RNA-level signal measured in tissue, not inherited DNA variation or protein activity | Calling high expression a mutation |
| SERPINB2 | Gene encoding plasminogen activator inhibitor-2 (PAI-2); exploratory candidate in this project | Calling it Seraphin or a validated diagnostic test |
| ACQ | Asthma Control Questionnaire; higher scores indicate worse control | Treating ACQ as identical to disease severity or FEV1; version/timing unresolved |
| FEV1 | Forced expiratory volume in one second, a lung-function measure | Equating it with all symptoms or overall clinical benefit |
| Severity vs control | Severity classification and current control are distinct; treatment history matters | Assuming high ACQ always means severe asthma |
| Spearman rho | Correlation of ranks; direction and strength of monotonic association | Interpreting correlation as causation or a single patient's coefficient |
| Median | Middle value; group medians describe location, not overlap or individual classification | Inferring diagnostic accuracy from group medians |
| Severity-centered rank correlation | Rank both variables over all 38 observations; subtract each severity-group mean rank separately; correlate residual ranks | Averaging three group correlations or removing patients |
| Confounding / alternative explanation | Severity and treatment exposure are intertwined here; all 13 zero-ICS records were mild | Claiming severity adjustment removes every confounder or proves a causal mechanism |
| Leave-one-out | Recompute after deleting one record; 38 overlapping subsets of 37 | Treating 38 iterations as independent patients or a confidence interval |
| Stratified bootstrap | 10,000 draws with replacement, preserving group counts 14/13/11; recompute ranks and estimates | Thinking bootstrap always includes zero, or that CI is a probability statement about a fixed parameter |
| 95% confidence interval | Uncertainty under method assumptions; adjusted interval includes zero | Treating overlap as proof of equivalence |
| Robustness vs generalizability | Stability under one deletion does not guarantee replication in new cohorts | Claiming 38/38 means universally true |
| log2 change | Follow-up minus baseline on log2 scale; exponentiate base 2 for fold change | Treating −1.532 as a percentage |
| Placebo comparison | Difference in mean paired expression changes between trial arms | Confusing within-arm change with between-arm difference |
| Pharmacodynamic vs predictive biomarker | Molecular response after drug versus baseline marker modifying treatment benefit compared with control | Calling a within-treatment correlation validated prediction |
| Clinical vs molecular endpoint | Expression changes are molecular; FEV1 and ACQ are clinical measures | Claiming expression decrease necessarily improves symptoms |
| Reanalysis vs independent replication | Reanalysis of the same public trial is not an independent new trial | Presenting prior published results as new discoveries |

## Numerical anchors

- GSE89809: n=38 (14 mild, 13 moderate, 11 severe). Median ACQ 0.655/1.286/2.714; median expression 5.853/5.590/3.746 log2. Within-group rho +0.425/−0.669/−0.032.
- Pooled rho −0.536; stratified bootstrap interval −0.709 to −0.322. Severity-centered rho −0.310; interval −0.569 to +0.022. Difference +0.226; paired interval +0.078 to +0.438. Magnitude attenuation about 42%, not percent causally explained.
- All 38 single deletions preserved attenuation and both negative signs. Centered range −0.364 to −0.246; attenuation +0.1996 to +0.2696.
- Severe-only GSE89809 brushing n=11 rho −0.032 (approximately −0.73 to +0.63); GSE143303 biopsy n=42 rho +0.294 (approximately −0.02 to +0.56). Both intervals include zero; different signs do not establish different population correlations.
- GSE4302: 19 fluticasone / 13 placebo complete pairs. Mean changes −1.324 / +0.208 log2; difference −1.532 (95% Welch CI −2.191 to −0.872, p=0.00004796); geometric fold-change ratio 0.346. Same-trial reproduction, no individual clinical endpoint linkage.
- Woodruff et al. 2007 published qPCR within-fluticasone-arm baseline expression vs 4-week FEV1 improvement r=+0.53; expression change vs improvement r=−0.62 (4 weeks), −0.65 (8 weeks). Not our calculated results.

## Evidence links

- [Severity methods](../../results/2026-12-01-serpinb2/severity-check.md)
- [Sensitivity analysis](../../results/2026-12-15-serpinb2-sensitivity/README.md)
- [Trial analysis](../../results/2026-12-02-gse4302-serpinb2/README.md)
- [Consistency audit](../research/2026-12-16-research-consistency-audit.md)
- [Student annotations](../../research/student-investigations/2026-12-16-student-annotations.md)

## Defense priorities

Explain why the pooled association weakened, why LOO and bootstrap are not contradictory, why severe-only cohorts cannot establish reversal, why steroid response is not clinical prediction, and what the student personally contributed. Keep the two research questions complementary rather than implying one causal chain. No new analysis is reported here.
