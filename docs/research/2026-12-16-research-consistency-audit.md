# Research consistency audit — December 16, 2026

## Verdict and scope

The research has a coherent motivation: clinical labels and control scores may not fully describe airway molecular characteristics. The current capstone is an exploratory secondary analysis, not a new biomarker discovery or a validated treatment-selection tool. Its two complementary questions concern (1) the context dependence of the SERPINB2–ACQ association and (2) the molecular response to fluticasone in a previously published trial. These are separate questions, not a single causal chain.

## Numerical cross-check

An AI-assisted independent implementation of average-tie ranks, Pearson correlation of ranks, severity-group mean centering and single-record omission was run against the committed [patient table](../../results/2026-12-01-serpinb2/patients.csv). The paired trial means were recalculated from the baseline and follow-up columns of [pairs.csv](../../results/2026-12-02-gse4302-serpinb2/pairs.csv).

| Quantity | Recalculated |
|---|---:|
| GSE89809 pooled, n=38 | −0.5356615681 |
| GSE89809 severity-centered | −0.3096946821 |
| GSE89809 severe subset, n=11 | −0.0319638035 |
| GSE143303 severe biopsies, n=42 | +0.2937718872 |
| Leave-one-out pooled range | −0.569972 to −0.501423 |
| Leave-one-out centered range | −0.363734 to −0.245982 |
| Centered minus pooled range | +0.199629 to +0.269562 |
| Attenuation | 38/38 |
| Fluticasone mean change, n=19 | −1.3236167604 |
| Placebo mean change, n=13 | +0.2081599925 |
| Between-arm difference | −1.5317767528 |
| Ratio of geometric mean fold changes | 0.3458511712 |

All 80 cross-sectional sample accessions were distinct; the trial had 32 distinct subject labels, and every stored change equaled follow-up minus baseline. These values agree with the committed results. This audit did not repeat the original GEO extraction, participant linkage beyond the recorded identifiers, bootstrap or Welch intervals, or verify the trial's missing clinical outcomes. The earlier [severity check](../../results/2026-12-01-serpinb2/severity-check.md) reports a centered interval of −0.569 to +0.022 and a paired difference interval of +0.078 to +0.438. The [omission check](../../results/2026-12-15-serpinb2-sensitivity/README.md) tests single-record influence, not external replication or population-level certainty.

## Claim-to-evidence audit

| Research question | Supported finding | Boundary |
|---|---|---|
| Does SERPINB2 track control within asthma? | Negative pooled association in GSE89809. | Not causal; ACQ version/timing unresolved; no diagnostic accuracy measured. |
| Does recorded severity matter? | Centering weakened the association by 0.226; all single omissions attenuated it. | Group composition contributes descriptively; cannot isolate severity from treatment or other factors. |
| Is expression higher in severe asthma? | In this brushing table median log2 signals are 5.853 mild, 5.590 moderate, 3.746 severe. | The student's hypothetical higher-severe example is not the observed direction. Medians are descriptive, not classification validation. |
| Does the association generalize? | Severe brushing −0.032 and severe biopsy +0.294; both intervals include zero. | Different tissues, eligibility, assays and ACQ comparability; neither a demonstrated reversal nor successful validation. |
| Does expression respond to fluticasone? | Same-trial microarray reanalysis: difference −1.532 log2 (reported Welch 95% CI −2.191 to −0.872). | Reproduction of prior direction in 32 complete pairs, not a new independent trial; ten original asthma participants excluded from complete-pair analysis. |
| Does expression predict clinical benefit? | Prior Woodruff study reported within-fluticasone qPCR correlations with FEV1 improvement. | Our paired data lack linked FEV1/ACQ; no individual prediction model or treatment-by-baseline-marker interaction tested. |

Recorded corticosteroid exposure is a plausible explanation for part of the cross-sectional pattern, not an established mediation mechanism. All 13 zero-ICS records in GSE89809 were mild, making severity and medication difficult to disentangle. ACQ is recent control, severity is a source-defined classification, and FEV1 measures lung function; none is interchangeable. See [severity comparability](2026-12-02-severity-comparability.md) and [ACQ analysis](../../results/2026-12-01-serpinb2/README.md).

## Prior work checked

Woodruff et al. (2007), PNAS 104:15858–15863, [DOI](https://doi.org/10.1073/pnas.0707413104), Results p. 15860 (article text accessible via [author-paper copy](https://www.researchgate.net/publication/5946906_Genome-wide_profiling_identifies_epithelial_cell_genes_associated_with_asthma_and_with_treatment_response_to_corticosteroids)), reports qPCR baseline SERPINB2 versus four-week FEV1 improvement r=+0.53, p=0.027, and expression change versus FEV1 improvement r=−0.62, p=0.010 (four weeks) and r=−0.65, p=0.009 (eight weeks), within the treated group. The main-text statistics were checked against that copy; the original supplementary material and participant-level clinical measurements were not accessed. The baseline association is prior evidence relevant to prediction, not proof of a differential treatment benefit. The published clinical correlations use qPCR, while our molecular analysis uses microarray probe 204614_at.

Related work includes [Bhakta et al. 2013 three-gene Th2 metric](https://pubmed.ncbi.nlm.nih.gov/23866775/) and [2021 GSE89809 coexpression analysis](https://doi.org/10.1186/s12920-021-00892-4). Therefore do not claim that SERPINB2, its steroid response, or gene-expression relationships with ACQ were first discovered here. The narrower student contribution is the documented exploratory question, specific secondary analyses, checks and interpretation; a comprehensive novelty search has not been completed.

## Submission decision

Keep the existing scope and preserve unfavorable results. Describe the principal contribution as a context-sensitive reanalysis of ACQ associations with a complementary same-trial treatment-response reproduction. If time permits, verify ACQ versions and sampling times and investigate access to the linked clinical outcomes; do not impute missing outcomes or expand into a clinical prediction claim before the December 23 deadline. A future predictive study would require pretreatment marker values, linked outcomes in both treatment arms, a treatment-by-marker interaction, appropriate covariates, and external validation.

Student reasoning is documented separately in [annotations](../../research/student-investigations/2026-12-16-student-annotations.md). The final personal synthesis is still pending. AI assisted with this audit, calculations, translation and drafting. No new biological experiment or clinical validation was performed.
