# SERPINB2 capstone handoff from analysis to presentation

**December 2, 2026.** Aim to finish the English report, PDF, and five-minute presentation by December 20. Final submission is December 23 (Korea time).

## Research question and scope

How does the association between airway SERPINB2 expression and asthma control change when accounting for recorded asthma severity, and how does SERPINB2 expression change after inhaled fluticasone versus placebo?

SERPINB2 is the candidate biomarker. ACQ measures recent asthma control. Severity categories come from the original cohorts.

## Completed analysis

- **GSE89809.** The 38 bronchial brushing records include 14 mild, 13 moderate, and 11 severe cases. The pooled Spearman correlation was −0.536 (95% stratified bootstrap interval −0.709 to −0.322). The correlation of ranks centered within each severity category was −0.310 (−0.569 to +0.022). The paired change in estimates was +0.226 (+0.078 to +0.438). Interpret this as attenuation in this cohort. The adjusted estimate and interval leave uncertainty about the residual association. [Severity analysis](../../results/2026-12-01-serpinb2/severity-check.md)
- **GSE143303.** Among 42 severe asthma biopsy records with numeric ACQ, Spearman correlation was +0.29 (95% interval −0.02 to +0.56). The 11 severe brushing cases had an estimate of −0.03 (−0.73 to +0.63). Tissue, eligibility, and equivalence of the severity definitions limit the comparison. [Original two-cohort analysis](../../results/2026-12-01-serpinb2/README.md) · [Severity criteria review](../research/2026-12-02-severity-comparability.md)
- **GSE4302.** Matched 32 participants with baseline and one-week expression records. Mean changes were −1.324 log₂ units in the 19 fluticasone participants and +0.208 in the 13 placebo participants. The difference was −1.532 log₂ units (95% CI −2.191 to −0.872). The geometric mean fold-change ratio was 0.346 (0.219 to 0.546). This reproduces the direction that Woodruff et al. published in 2007 using the same trial. The analysis quantified a molecular response. Linked individual changes in ACQ and FEV1 were unavailable in the analyzed matrix. [Paired analysis, table, and code](../../results/2026-12-02-gse4302-serpinb2/README.md)

The literature search identified prior studies linking SERPINB2 to asthma control. The exact two-cohort continuous ACQ comparison and the same-sample severity adjustment remain the most distinctive parts of this capstone. Priority remains unverified. [Literature review](../research/2026-12-02-serpinb2-steroid-response.md)

## Resume here

1. **Pending.** Run 38 leave-one-out checks in GSE89809. Remove one record per run, recompute both overall ranks and severity-centered ranks, then record both correlations and adjusted minus pooled. Report the range of differences and the number of runs with attenuation. Treat it as a sensitivity check for single-record influence.
2. Update the English report and five-minute slide draft. Put ACQ and severity at the center and use GSE4302 to show the molecular response. Current slide materials predate the GSE4302 result. Carry forward any unresolved ACQ version and timing details as limitations. [Slide draft](../presentation/serpinb2-presentation.html) · [Speaker notes](../presentation/serpinb2-speaker-notes.md)
3. Have the student explain, in their own words, why the same 38 records were analyzed twice and what the randomized trial estimates about gene expression. Record the student's interpretation and accurately disclose AI assistance with the statistics and drafts.

## Prompt for a new chat

> Continue my SERPINB2 asthma capstone using this handoff. First run the pending leave-one-out check and explain what it shows in Korean. Then incorporate the verified findings into my English report and five-minute presentation, with Korean practice notes for explaining them without a script. The deadline is December 23.
