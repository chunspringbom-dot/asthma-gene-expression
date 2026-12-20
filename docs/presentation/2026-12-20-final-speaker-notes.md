# Final presentation — speaker notes

Chanyoung Kang | DICS Grade 11 Capstone | December 22, 2026

Revised 15-slide presentation, five-minute target. English draft incorporating the student's personal account of the research journey. Rehearse aloud and adapt the wording; timing is estimated. Images are AI-generated conceptual illustrations, not documentary evidence.

## Slide 1 — Airway SERPINB2 Expression in Asthma

0:00–0:15. Hello. This project began when I had very little experience with research. It eventually developed into an exploratory study of airway SERPINB2 expression and asthma.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
AI-generated conceptual bronchial airway illustration; artistic representation, not an actual patient or documentary photo.

## Slide 2 — I started knowing almost nothing

0:15–0:30. At first I did not know how to conduct professional research. I was unfamiliar with scientific papers, using GPT effectively, and even what GitHub was. I spent a lot of time trying to find a direction.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md
AI-generated illustrative photograph of a student learning research; artistic representation, not an actual patient or documentary photo.

## Slide 3 — From reading papers to asking questions

0:30–0:50. I thought that reading a paper thoroughly might naturally lead to something useful. I recorded what I understood, but eventually wondered what value a summary alone could have. I was advised that a project should begin with a question, so I changed direction.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 4 — The COPD paper changed my thinking

0:50–1:15. COPD is a disease with diverse clinical characteristics. The paper asked whether some COPD patients shared the type 2 expression pattern previously associated with asthma. The signature related to lower lung function and clinical inflammatory features, rather than simply a history of asthma. This suggested to me that a disease can involve different molecular patterns.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://doi.org/10.1164/rccm.201408-1458OC
AI-generated conceptual illustration of molecular heterogeneity in lungs; artistic representation, not an actual patient or documentary photo.

## Slide 5 — My own research question

1:15–1:35. Many conventional disease labels predate modern genomics. I wondered whether variation in gene expression could help explain why people with the same disease have different symptoms, and whether it could help distinguish molecular subgroups. That became my research direction. Expression is not the same as inherited DNA variation.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 6 — November: from disease labels to asthma control

1:35–1:50. I narrowed the question to asthma because individual ACQ scores and airway expression data were available. I initially expected higher inflammatory expression to accompany worse control. The analysis ultimately used the full ACQ range rather than a cutoff.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 7 — December: selecting SERPINB2

1:50–2:05. Previous work identified POSTN, CLCA1 and SERPINB2 as a type 2 gene signature. I selected SERPINB2 after inspecting initial patterns. That made it a candidate for deeper analysis, but does not establish that it is the best gene.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://doi.org/10.1073/pnas.0707413104
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 8 — The first result contradicted my expectation

2:05–2:20. The pooled Spearman correlation was negative, contrary to my initial hypothesis. I asked whether severity, cohort differences or medication could explain the pattern.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 9 — Severe-only estimates remain uncertain

2:20–2:35. The severe brushing subset gave a near-zero estimate, while the severe biopsy cohort gave a positive estimate. Both confidence intervals include zero. Because specimens and criteria differ, these estimates establish neither a reversal nor generalizability.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303

## Slide 10 — Severity centering weakens the association

2:35–3:00. I kept all 38 records and ranked both variables. We subtracted each severity group’s mean rank from each observation. Correlation weakened by 0.226, from minus 0.536 to minus 0.310. The centered interval includes zero. This removes group mean rank differences, not all confounding.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/results/2026-12-01-serpinb2/severity-check.md

## Slide 11 — Fluticasone reduced the expression signal

3:00–3:30. Since medication might explain part of the pattern, we analyzed a separate trial. After one week, the fluticasone group’s mean expression change was minus 1.324, compared with plus 0.208 for placebo. The difference was minus 1.532 log-two units, with an interval below zero. This reproduces a molecular response already reported in the same trial, but we could not link each patient’s expression change to ACQ or FEV1.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-02-gse4302-serpinb2
- https://doi.org/10.1073/pnas.0707413104

## Slide 12 — Attenuation survives every single deletion

3:30–3:50. I asked if one unusual patient could drive the attenuation. We omitted each record once and recalculated the analysis. All 38 omissions retained attenuation, although the size varied. This is robustness within this sample, not external replication or a confidence interval.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-15-serpinb2-sensitivity

## Slide 13 — Conclusion: SERPINB2 remains a candidate

3:50–4:10. The data support two findings: the clinical association depends on how the data are grouped, and SERPINB2 expression responds to fluticasone in this trial. I now describe SERPINB2 as a candidate, rather than as a validated clinical biomarker.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 14 — Limitations

4:10–4:35. The cohorts differ in tissue and eligibility. Severity and steroid use overlap, and the estimates remain uncertain despite the sensitivity check. The trial supports an expression response, but cannot establish a predictive biomarker because our table lacks linked clinical outcomes. My candidate selection was also exploratory.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 15 — Future research: towards precision medicine

4:35–5:00. I want to independently reproduce the analysis, compare other candidate genes and test longitudinal expression against clinical outcomes such as exacerbations. My long-term goal is molecular patient classification that supports more precise treatment. I directed the questions and interpretation, while AI helped implement calculations and prepare documentation. Thank you.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Defense preparation

- Why SERPINB2 was selected and why the selection is exploratory.
- What severity centering does and does not adjust for.
- What leave-one-out sensitivity analysis establishes, and what it cannot establish.
- Why different severe-only cohorts do not establish a reversal.
- Pharmacodynamic versus predictive biomarkers; why expression change alone does not establish clinical benefit.
- Student-directed questions and interpretation versus AI-assisted computation, illustration and drafting.
