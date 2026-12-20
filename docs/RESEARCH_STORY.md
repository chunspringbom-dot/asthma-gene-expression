# How the asthma project came to focus on SERPINB2

English · [한국어](RESEARCH_STORY_KO.md)

## How the question changed

In October, the student planned to compare gene expression in airway cells from people with asthma and healthy volunteers. While assessing GSE67472, the student asked what repeating a known comparison could teach them. The work at this stage consisted of checking the dataset and choosing a research direction. [Initial feasibility review](../research/initial-dataset-feasibility-review.md)

A paper on an asthma-associated inflammatory pattern in people with COPD drew the student's attention to differences among patients who share a diagnosis. On November 24, the student proposed comparing Th2-high and Th2-low asthma and examining how gene expression relates to lung function, measured by FEV₁. [Student hypothesis and feedback](../research/student-investigations/2026-11-24-q9-th2-low-asthma.md)

On November 25, the student narrowed the question further. Do people with similar asthma symptoms also show similar airway inflammation? Ranking differences across diseases or evaluating clinicians' judgments would require other kinds of evidence. Public asthma records paired an Asthma Control Questionnaire (ACQ) score with airway gene expression for individual patients, making it possible to examine those two measurements together. [Question and rationale](../research/student-investigations/2026-11-25-classification-question.md)

On December 1, the student selected SERPINB2 after seeing initial candidate correlations. This exploratory choice was not preregistered. The analysis measured rank association across the ACQ range. The ACQ 2.0 examples illustrated the original question, and no separate within-bin variability analysis followed. The student expected higher expression with poorer control. The unexpected negative correlation prompted checks of severity and corticosteroid exposure as possible influences. A separate trial supplied data for a second question. How did expression change after inhaled fluticasone compared with placebo? [Why SERPINB2 was selected](decisions/DECISION-2026-12-01-serpinb2.md)

## What the analyses showed

**Why analyze the same 38 people twice?** Across all 38 participants in GSE89809, higher ACQ scores tended to accompany lower SERPINB2 expression (Spearman correlation −0.536). For the second calculation, each participant's ACQ rank and expression rank were centered on the corresponding mean ranks for their severity group. The correlation weakened to −0.310 (95% interval −0.569 to +0.022). Differences among severity groups may account for part of the overall association. The original study supplied the severity categories. ACQ measured recent asthma control. [Severity analysis](../results/2026-12-01-serpinb2/severity-check.md)

**Did the pattern carry over to another cohort?** The estimated correlation was +0.29 across 42 severe asthma biopsy records in GSE143303 and −0.03 in the 11 severe cases from the first cohort. Both estimates were uncertain. Differences in tissue sampling and eligibility also limit what their signs can tell us about severe asthma. [Comparison of severity criteria](research/2026-12-02-severity-comparability.md)

**What did the drug trial measure?** In GSE4302, each participant's baseline expression was subtracted from their expression one week later. The mean change was −1.324 log₂ units among 19 participants who received fluticasone and +0.208 among 13 who received placebo. The larger decline with fluticasone reproduced the direction previously reported from the same trial. Our paired data lack linked individual changes in ACQ and FEV₁. Woodruff et al. (2007) reported qPCR expression-change correlations with FEV₁ improvement within the fluticasone arm at four weeks (r = −0.62) and eight weeks (r = −0.65), and a baseline-expression association at four weeks (r = +0.53). These are prior findings from the same trial, not computed clinical results here; neither these associations nor our analysis validate a treatment-selection biomarker. [Paired results and code](../results/2026-12-02-gse4302-serpinb2/README.md)

## Where to find the evidence

| Location | Contents |
|---|---|
| [Research](../research) | The student's question and the rationale for analyzing ACQ and SERPINB2 |
| [Decisions](decisions) and [research reviews](research) | Gene selection, submission scope, severity criteria, and prior studies |
| [Results](../results) | December 1 correlation tables, figure, and code, followed by the December 2 paired trial analysis |
| [Reports](reports) and [presentation](presentation) | November classroom progress report, five-minute slide draft, and speaker notes |
| [Current handoff](handoffs/2026-12-15-final-verification-to-student-annotation.md), [roadmap](PROJECT_ROADMAP.md), and [changelog](PROJECT_CHANGELOG.md) | Next steps, deadlines, and the history of research decisions |
| [Remnant](REMNANT_GUIDE.md) | Superseded roadmaps and the deferred treatment-response prediction proposal |

The student proposed questions and chose the research direction. AI assisted with code, statistical calculations, and drafts. On December 15, all 38 single-record omissions retained attenuation, and the December 16 audit recalculated the point estimates from committed tables. See the [consistency audit](research/2026-12-16-research-consistency-audit.md) and [student annotations 01–05](../research/student-investigations/2026-12-16-student-annotations.md). The final student synthesis, remaining sensitivity-defense questions, ACQ metadata verification, English report, PDF and presentation remain open.
