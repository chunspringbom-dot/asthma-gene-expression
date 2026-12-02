# Asthma capstone handoff · December 1, 2026

**Final submission: December 23, 2026 (Korea time).** Aim to finish the English report, PDF, and five-minute presentation by December 20, with December 21–22 available for corrections and rehearsal. SAT remains the priority through December 6.

## Research question

How consistent is the association between Asthma Control Questionnaire (ACQ) scores and airway SERPINB2 expression across two asthma cohorts, including when the bronchial brushing cohort is restricted to severe asthma?

## Completed work

The student selected this direction after reviewing results for several candidate genes. The analyses are exploratory. GEO sample metadata and expression values were linked. The analysis used within-cohort Spearman correlations and 95% percentile intervals from 10,000 paired bootstrap resamples.

| Dataset and population | n | Spearman ρ | 95% interval |
|---|---:|---:|---:|
| GSE89809 bronchial brushings, all asthma severities | 38 | −0.54 | −0.71 to −0.29 |
| GSE89809 bronchial brushings, severe subset of the same cohort | 11 | −0.03 | −0.73 to +0.63 |
| GSE143303 endobronchial biopsies, severe asthma with numeric ACQ | 42 | +0.29 | −0.02 to +0.56 |

The negative estimate in GSE89809 moved toward zero after restriction to severe asthma. Both severe-only intervals include zero. The estimate for the 11 patients is imprecise. Differences in tissue, patient selection, severity, treatment, and ACQ documentation limit cross-cohort interpretation. The results are unadjusted and support a descriptive comparison of associations.

ACQ 2.0 cases can motivate the question in the introduction. The full ACQ range provides the main evidence. Existing treatment and inflammatory phenotype tables are optional appendix material.

## Presentation and verification update

- [Six-slide English presentation draft](../../../docs/presentation/serpinb2-presentation.html) and [Korean rehearsal notes with English speaking prompts](../../../docs/presentation/serpinb2-speaker-notes.md).
- Recalculated the group counts, correlations, and intervals from the committed analysis table. The 38 brushing records include 14 mild, 13 moderate, and 11 severe cases. The biopsy series describes 47 severe asthma cases, with 42 retained by the numeric ACQ filter.
- The source records confirm the tissue labels. Keep exact ACQ version and timing open pending the original methods or supplements. Re-extraction from all original GEO inputs remains pending.
- The student should explain the question, the three comparison groups, the full-cohort negative correlation, and the uncertainty in severe asthma without reading a script. Record only the research contributions each person or tool completed.

## Scope and schedule

| Dates | Deliverable |
|---|---|
| Dec 7–10 | Finish source verification for ACQ version and timing. Check the original extraction where possible and document unresolved details. |
| Dec 11–15 | Revise the English Methods and Results draft and practice explaining slides 1–4. |
| Dec 16–18 | Rehearse the five-minute talk and answer follow-up questions without notes. Use the student’s explanation in Discussion and Conclusion. |
| Dec 19–20 | Finalize the English report, presentation, references, and contribution statement. Export the report PDF and check repository links. |
| Dec 21–23 | Use Dec 21–22 for corrections. Submit Dec 23. |

A third cohort, additional genes, causal treatment models, and new subgroup analyses are deferred. The final report, report PDF, and student rehearsal are pending.

## Open these files first

- [Active roadmap v1.5](../../../docs/PROJECT_ROADMAP.md) and [deadline decision](../../../docs/decisions/DECISION-2026-12-01-dec23-submission.md)
- [Changelog and timeline](../../../docs/PROJECT_CHANGELOG.md)
- [Analysis notes, data, and code](../../../results/2026-12-01-serpinb2/README.md), [summary table](../../../results/2026-12-01-serpinb2/summary.csv), and [scatterplot](../../../results/2026-12-01-serpinb2/serpin.png)

## Resume prompt

> Continue my asthma capstone from this handoff and roadmap v1.5. The submission deadline is December 23. Use the existing slide draft and rehearsal notes. Finish checking ACQ metadata and help me explain the full cohort and severe asthma findings in my own words. Use that interpretation to finish the English report and presentation.
