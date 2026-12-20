# Final presentation — speaker notes

Chanyoung Kang | DICS Grade 11 Capstone | December 22, 2026

17 slides in presentation order. The HTML uses text equivalents for visual slides. Timing depends on rehearsal. AI assisted with drafting and analysis.

## Slide 1 — Airway SERPINB2 Expression in Asthma

Hello. This project began when I had very little experience with research. It eventually developed into an exploratory study of airway SERPINB2 expression and asthma.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md

## Slide 2 — I didn't know where to start

At first I did not know how to conduct professional research. I was unfamiliar with scientific papers, using GPT effectively, and even what GitHub was. I spent a lot of time trying to find a direction.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 3 — Just do it.

I started by reading and taking notes. I hoped that once I understood each paragraph, an idea would come to me.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 4 — What was I trying to find out?

Sometimes a single paragraph took a long time. Even when I understood it, I wondered what my notes added.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 5 — A question of my own

My teacher advised me to start with a question. What did I want to know about the patients in the paper?

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 6 — The paper that gave me a question

Christenson and colleagues found that some people with COPD shared a type 2 inflammatory pattern seen in asthma. That helped me understand how patients with one diagnosis could differ biologically.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://doi.org/10.1164/rccm.201408-1458OC

## Slide 7 — My own research question

Could gene expression help explain clinical differences among people with the same diagnosis? I was asking about gene activity. I wasn’t comparing inherited DNA sequences.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 8 — How I narrowed the question

On November 25, I narrowed this to asthma. GSE89809 paired airway measurements with ACQ scores. Higher ACQ means poorer control. I wondered about variation at similar scores. I measured correlation across the full range. I didn’t calculate variation within ACQ bins.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md
- [Dated decision](../decisions/DECISION-2026-11-25-asthma-control.md)

## Slide 9 — Why SERPINB2?

Th2 cells produce IL-4, IL-5 and IL-13. Innate cells called ILC2s also release IL-5 and IL-13. POSTN, CLCA1 and SERPINB2 can reflect this pathway, which differs from clinical severity. On December 1, I chose SERPINB2 after seeing initial correlations. I hadn’t preregistered that choice.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://doi.org/10.1073/pnas.0707413104
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4922699/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8453334/
- https://pubmed.ncbi.nlm.nih.gov/19483109/
- [Dated decision](../decisions/DECISION-2026-12-01-serpinb2.md)

## Slide 10 — My first result surprised me

I expected higher expression with poorer control. In 38 records, pooled Spearman rho was minus 0.536. That surprise made me ask how severity and corticosteroid exposure might influence the association.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 11 — Did the severe asthma cohorts agree?

The severe-only estimates were minus 0.032 in 11 brushings and plus 0.294 in 42 biopsies. Both intervals include zero. Different specimens and selection criteria make a direct comparison difficult.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303

## Slide 12 — How did severity affect the estimate?

We subtracted the mean ranks within each severity group. Across the same 38 records, the correlation weakened to minus 0.310. Its 95% interval ran from minus 0.569 to plus 0.022. Severity and steroid exposure overlapped, so confounding could remain.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/results/2026-12-01-serpinb2/severity-check.md

## Slide 13 — What changed after one week?

In a separate trial, GSE4302, the one-week change with fluticasone minus the change with placebo was minus 1.532 log-two units. The 95% interval ran from minus 2.191 to minus 0.872. This reproduced a molecular response. We lacked paired clinical changes to test symptom improvement.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-02-gse4302-serpinb2
- https://doi.org/10.1073/pnas.0707413104

## Slide 14 — Was one record driving the result?

I asked if one unusual patient could drive the attenuation. We omitted each record once and recalculated the analysis. All 38 omissions retained attenuation, although the size varied. This is robustness within this sample, not external replication or a confidence interval.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/tree/main/results/2026-12-15-serpinb2-sensitivity

## Slide 15 — What did I find?

The data support two findings: the clinical association depends on how the data are grouped, and SERPINB2 expression responds to fluticasone in this trial. I now describe SERPINB2 as a candidate, rather than as a validated clinical biomarker.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 16 — What I could not conclude

The cohorts differ in tissue and eligibility. Severity and steroid use overlap, and the estimates remain uncertain despite the sensitivity check. The trial supports an expression response, but cannot establish a predictive biomarker because our table lacks linked clinical outcomes. My candidate selection was also exploratory.

**Sources**

- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/docs/reports/2026-12-20-final-research-report.md
- https://github.com/chunspringbom-dot/asthma-gene-expression/blob/main/research/student-investigations/2026-12-16-student-annotations.md

## Slide 17 — What I want to study next

I want to independently reproduce the analysis, compare other candidate genes and test longitudinal expression against clinical outcomes such as exacerbations. My long-term goal is molecular patient classification that supports more precise treatment. I directed the questions and interpretation, while AI helped implement calculations and prepare documentation. Thank you.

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
