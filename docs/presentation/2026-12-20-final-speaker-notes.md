# Final presentation — speaker notes

Chanyoung Kang | DICS Grade 11 Capstone | December 22, 2026

Five-minute target. English draft based on the final report. Rehearse aloud and adapt the wording into your own language; times are estimates.

## Slide 1 — Introduction

0:00–0:20. Hello, my research began with a question about how the same disease can have different biological characteristics. I focused on a gene called SERPINB2 in asthma and investigated its relationship with clinical control and corticosteroid response.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 2 — Research motivation

0:20–1:05. The original paper made me question whether a clinical diagnosis captures all of the underlying biology. I narrowed my question to asthma and chose SERPINB2 after exploring candidate genes, so this selection was exploratory. ACQ measures recent asthma control: a higher score means worse control. Gene expression describes how much RNA is measured for a particular gene. I asked whether these two measurements move together and whether the relationship changes across patient groups.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://doi.org/10.1164/rccm.201408-1458OC
- https://doi.org/10.1073/pnas.0707413104

## Slide 3 — Severity-centered analysis

1:05–2:00. I expected an inflammatory gene to track worse asthma control, but the pooled correlation was negative. Spearman compares ranks rather than the original numerical scale. I kept all 38 records and removed the differences in mean ranks between recorded severity groups for both variables. The correlation weakened from minus 0.536 to minus 0.310. Its confidence interval includes zero. This suggests that the pooled pattern partly reflects group differences, but it does not prove that severity is the cause or remove every confounder.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/results/2026-12-01-serpinb2/severity-check.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 4 — Severe-only comparison

2:00–2:35. In the severe brushing subset, the estimate was almost zero. In a separate severe biopsy cohort, it was positive. Both intervals include zero, and the samples differ in tissue and eligibility. The 11 severe brushing samples are part of the original 38. We cannot conclude that the association truly changes direction or generalizes to another cohort.

**Sources**

- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 5 — Leave-one-out sensitivity analysis

2:35–3:15. I wondered whether one unusual sample might be driving the change. We removed each record once and recalculated both correlations. Every omission preserved attenuation. The differences ranged from about 0.200 to 0.270. This supports stability within the observed table. It is not independent validation, and the range is not a confidence interval. The centered population-level association remains uncertain.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-15-serpinb2-sensitivity
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 6 — Corticosteroid response

3:15–4:10. I considered medication as another possible factor. Using a separate published corticosteroid trial, we compared paired changes in expression between 19 fluticasone and 13 placebo participants. The mean changes were minus 1.324 and plus 0.208 log-two units. The difference was minus 1.532, with an interval below zero. This reproduces the molecular direction reported in the same trial. However, our paired table lacks linked individual clinical outcomes. Lower expression is not proof of symptom improvement and does not predict who benefits from steroids.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-02-gse4302-serpinb2
- https://doi.org/10.1073/pnas.0707413104
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 7 — Conclusion and future research

4:10–5:00. I learned that a result can change when we consider the composition of a dataset, and even a stable result has limitations. SERPINB2 remains a candidate, not a validated predictive biomarker. Next, I want to reproduce the work independently, compare other genes and test whether longitudinal expression and linked clinical outcomes can improve our understanding of asthma subtypes and treatment response. I directed the questions, hypotheses and interpretation with guidance, while AI assisted with coding, calculations, figures and drafting. The most important lesson was to question results rather than simply accept them. Thank you.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Defense preparation

- Why SERPINB2 was selected and why the selection is exploratory.
- What severity centering does and does not adjust for.
- What leave-one-out sensitivity analysis establishes, and what it cannot establish.
- Why different severe-only cohorts do not establish a reversal.
- Pharmacodynamic versus predictive biomarkers; why expression change alone does not establish clinical benefit.
- Student-directed questions and interpretation versus AI-assisted computation and drafting.
