# Airway SERPINB2 Expression in Asthma: Clinical Associations, Severity Context, and Corticosteroid Response

**Final Research Report | G11 Pre-Med Research Capstone | DICS**

**Student:** Chanyoung Kang  
**Date:** December 20, 2026  
**Project period:** October 13–December 20, 2026  
**Study type:** Student-led, AI-assisted exploratory secondary-data analysis

[Project repository](https://github.com/chunspringbom-dot/asthma-gene-expression) · Evidence baseline: [78d28d7](https://github.com/chunspringbom-dot/asthma-gene-expression/commit/78d28d7a17118287732b95fef136d82644c71174)

## Abstract

Patients who share an asthma diagnosis may have different molecular characteristics, even when their clinical features appear similar. This capstone developed from a guided review of type 2 inflammation in asthma and chronic obstructive pulmonary disease (COPD) into an exploratory investigation of airway SERPINB2 expression. The study asked whether expression tracks recent asthma control and whether this relationship depends on recorded severity, then separately examined expression changes after inhaled corticosteroid treatment. Public GEO datasets supplied 38 asthma airway brushing records (GSE89809), 42 severe asthma biopsy records (GSE143303), and 32 complete baseline/week-one trial pairs (GSE4302). In GSE89809, pooled Spearman correlation between Asthma Control Questionnaire (ACQ) score and SERPINB2 was −0.536; after centering ranks by severity, it weakened to −0.310 (95% stratified bootstrap interval −0.569 to +0.022). All 38 single-record omissions retained attenuation. Severe-only estimates differed in sign but were uncertain: −0.032 in brushings and +0.294 in biopsies. In GSE4302, fluticasone minus placebo mean expression change was −1.532 log₂ units (95% Welch CI −2.191 to −0.872). This reproduces the published molecular direction in the same trial; linked participant-level clinical outcomes were unavailable in our analysis. These findings support further investigation of SERPINB2 as an exploratory candidate, not a validated diagnostic or predictive biomarker. The main contribution is a transparent, context-sensitive reanalysis that preserves uncertainty and unfavorable results.

**Keywords:** asthma heterogeneity; SERPINB2; ACQ; airway gene expression; severity; corticosteroids; sensitivity analysis; reproducibility

## 1. Research journey and motivation

### 1.1 October: From reading a paper to questioning disease classification

The student’s guiding question was whether differences in gene expression could help explain clinical differences among people with the same diagnosis. That question took shape over time.

The initial project considered comparing airway epithelial gene expression between asthma and healthy participants in GSE67472. The teacher-provided capstone framework emphasized evidence-based questions, reproducible analysis and honest limitations. At this point the student was learning asthma, biomarkers, statistics and GitHub; a dataset feasibility review was completed, but no GEO2R analysis was run.

The anchor paper by Christenson et al. (2015) investigated whether asthma-associated type 2 inflammatory expression patterns also characterized a subgroup of people with COPD. Its findings raised a broader question: if patients have the same diagnostic label, do their underlying molecular characteristics necessarily match? The paper reported that a type 2 signature related to clinical and inflammatory features, rather than simply to a history of asthma.

| Selected published association in Christenson et al. [1] | Reported direction | P |
|---|---|---:|
| T2S and lung function | Inverse | <0.001 |
| T2S and airway wall eosinophils | Positive | 0.003 |
| T2S and blood eosinophil percentage | Positive | 0.03 |
| T2S and bronchodilator reversibility | Positive | 0.01 |
| T2S and corticosteroid-associated improvement in hyperinflation | Positive | 0.019 |

These are prior published results, not statistics calculated in this capstone. They do not establish diagnostic accuracy or causation. The original asthma series and the COPD-related cohorts, including GLUCOLD, were distinct components of that study.

On October 27, the student questioned whether repeating known findings was meaningful and how legitimate reanalysis differed from copying. The project adopted a staged approach: understand earlier evidence, assess the literature and available data, and then pursue an independent question if feasible. No finalized new question or original analysis was completed on that date.

**Annotation 01 and 07-1 — student reasoning (AI-assisted synthesis).** Symptoms have underlying causes. The student wondered whether differences in gene expression could help explain why patients with similar symptoms might need different medicines. Reading the COPD paper prompted interest in supplementing conventional disease labels with molecular subtypes, potentially improving treatment decisions. The student retrospectively locates this motivation around the October 27 discussion.

**Scientific qualification.** Molecular information may complement clinical classification rather than replace it. Expression is not equivalent to inherited genetic variation, and an expression association alone cannot identify a mechanism or justify a medication choice. The October decision corroborates the strategic change, not the exact date of the student's personal motivation.

**Biological background from the literature**

Type 2 inflammation is an immune response that can affect the airway lining. T helper 2 (Th2) cells produce IL-4, IL-5 and IL-13. Group 2 innate lymphoid cells (ILC2s) can release IL-5 and IL-13 in response to signals from the lining. IL-4 promotes IgE production, IL-5 supports eosinophil survival and IL-13 can increase mucus production and alter epithelial gene expression. See [Current concepts of severe asthma](https://pmc.ncbi.nlm.nih.gov/articles/PMC4922699/) and the [review of type 2 pathways](https://pmc.ncbi.nlm.nih.gov/articles/PMC8453334/).

Woodruff et al. [2, 3] used epithelial expression of **POSTN** (periostin), **CLCA1** (chloride channel accessory 1) and **SERPINB2** (PAI-2) to characterize an IL-13-responsive pattern. Type 2-high and type 2-low describe stronger and weaker evidence of this immune pattern. Asthma severity describes the clinical burden and treatment required for control. Severe asthma can occur with either pattern. The capstone used recorded severity labels and did not assign inflammatory subtypes from one gene.

### 1.2 November: Narrowing the question

The November 24 guided literature review examined Christenson (2015), Woodruff (2007, 2009) and Kuo (2017). Woodruff reported epithelial expression differences involving POSTN, CLCA1 and SERPINB2 and investigated corticosteroid responses; the later study described Th2-high and Th2-low asthma. Kuo described molecularly distinct subgroups in moderate-to-severe asthma. These studies differ in populations, tissues, endpoints and methods; some reuse earlier cohorts. They were not combined in a meta-analysis.

On November 24, the student proposed comparing Th2-high and Th2-low asthma, with an additional expression score and FEV₁ as a possible outcome. On November 25, this broadened classification question was narrowed to an achievable within-asthma comparison: how much does airway gene expression vary among patients with similar recent asthma control? GSE89809 had individual ACQ values and airway expression records. The ACQ 2.0 examples motivated exploration; the final primary analysis used the full available ACQ range rather than a cutoff. Ranking heterogeneity across diseases or measuring clinician accuracy was deferred because suitable evidence was unavailable.

### 1.3 December: Selecting SERPINB2 and following unexpected results

SERPINB2 (serpin family B member 2, also called PAI-2) was already known from asthma-related epithelial gene-expression research. It is a member of a previously studied three-gene type 2 inflammatory metric with POSTN and CLCA1. On December 1 the student selected it after inspecting candidate patterns. The choice was exploratory and initial correlations were already known, not a preregistered selection or an independently validated screen.

**Annotation 02 — student reasoning (AI-assisted synthesis).** The student recalled that SERPINB2 appeared more directionally consistent than other genes during initial exploration and therefore wanted to investigate it more deeply. This is a rationale for selection, not evidence that it was quantitatively the best candidate; a systematic comparison remains future work.

The student expected higher inflammation-related expression to accompany poorer control (higher ACQ). Across 38 GSE89809 records the pooled Spearman correlation went in the opposite direction (ρ = −0.536). This prompted closer examination of severity and corticosteroid exposure as possible influences. The data could not isolate their effects. On December 2 the same 38 samples were reanalyzed with severity-centered ranks, and a separate fluticasone trial was analyzed. On December 15 single-record robustness was tested; on December 16 the committed tables were independently recalculated with AI assistance. By December 18 guided annotations 01–07 were complete. This report integrates those results in their research progression rather than presenting the final question as if it had been fixed before looking at data.

| Milestone | Documented output |
|---|---|
| Oct 13–27 | Repository, feasibility review, guided paper reading, staged research decision |
| Nov 24–25 | Four-paper evidence matrix; student hypothesis; within-asthma ACQ question |
| Dec 1–2 | SERPINB2 selection; cohort, severity and drug-trial results |
| Dec 15–16 | 38 single-record omissions; table-level consistency audit |
| Dec 17–18 | Guided interpretation, corrections, personal synthesis and future aims |
| Dec 20 | Final report integrating the committed evidence |

## 2. Research questions and design

**From the November 25 question to the analysis.** The [November decision](../decisions/DECISION-2026-11-25-asthma-control.md) proposed a predefined type 2 score and asked both how closely it tracked ACQ and how much expression varied at similar ACQ. The [December 1 decision](../decisions/DECISION-2026-12-01-serpinb2.md) followed initial candidate exploration. The resulting single-gene analysis measured rank association across the full ACQ range. A correlation describes whether higher scores tend to accompany higher or lower expression. It does not measure the spread of expression at a fixed score. ACQ 2.0 cases were illustrations only. No separate within-ACQ-bin variability analysis was performed.

**Primary question.** How consistently does airway SERPINB2 expression track recent asthma control across available cohorts, and how does the association change after considering recorded severity and corticosteroid exposure?

**Complementary question.** How does SERPINB2 expression change after one week of inhaled fluticasone relative to placebo in a previously published trial?

The initial expectation was that expression related to inflammatory activity might track worse control or reduced lung function. That expectation was revised when the observed pooled ACQ association was negative. The treatment analysis asks a distinct molecular-response question; it does not establish a causal chain linking severity, expression decline and symptom improvement.

### 2.1 Data sources and eligibility

| GEO series | Analyzed records | Specimen / comparison | Purpose |
|---|---:|---|---|
| GSE89809 [5] | 38 | Asthma airway epithelial brushings: 14 mild, 13 moderate, 11 severe | ACQ, severity, treatment strata and robustness |
| GSE143303 [6] | 42 | Severe asthma airway biopsies with numeric ACQ | Descriptive cross-cohort comparison |
| GSE4302 [7] | 32 complete pairs | Baseline and week-one airway epithelial expression: 19 fluticasone, 13 placebo | Separate treatment-associated molecular response |

The cross-sectional analysis used one record per included sample, with unique recorded subject identifiers in GSE89809. The severe brushing subset is part of the 38, not an additional cohort. All 80 cross-sectional sample accessions were distinct. The trial analysis included 32 paired participant labels; ten of the original 42 asthma participants were outside the complete-pair analysis. No new participant recruitment or biological experiment was performed.

ACQ assesses recent asthma control; higher scores indicate poorer control. Recorded severity is the source-defined clinical classification, not a synonym for ACQ. FEV₁ measures forced expiratory volume in one second, not symptom burden. Cohort-specific processed expression signals are on a log₂ scale and should not be interpreted as directly comparable absolute concentrations across platforms.

GSE89809's historical severity labels correspond to treatment steps 1 (mild), 2–3 (moderate), and 4–5 (severe) in the source clinical table. GSE143303 recruited severe cases with high-dose inhaled corticosteroid exposure; exact equivalence of severity definitions is unverified. GSE4302 had eligibility criteria and a steroid washout, but lacked the individual maintenance treatment-step data needed to reconstruct three comparable severity strata. We preserved source labels instead of manufacturing comparable groups.

### 2.2 Statistical methods

Processed series matrices and platform annotation files were used to identify SERPINB2 and extract paired expression and clinical metadata. The Python workflow used NumPy, SciPy and Matplotlib. Correlations were calculated separately by cohort using Spearman's rank correlation; average ranks were assigned to ties. The primary cross-sectional intervals used 10,000 paired bootstrap draws.

For the severity analysis, both variables were ranked across all 38 GSE89809 observations. For each variable, the mean rank of the observation's severity group was subtracted from its rank. The Pearson correlation of the two residual-rank vectors was then calculated. This preserves all 38 records while removing differences in group mean ranks. A 10,000-draw stratified paired bootstrap resampled within each group, retaining group sizes 14, 13 and 11, and recalculated pooled and centered estimates and their paired difference. This differs from the unstratified bootstrap used in the initial cohort comparison.

The subsequent leave-one-out analysis omitted one record at a time, recalculating ranks and group means for each set of 37. Corticosteroid and inflammatory phenotype strata were descriptive exploratory comparisons, not adjusted causal estimates.

GSE4302 used the processed GPL570 RMA log₂ matrix and probe 204614_at, identified as SERPINB2 in the original paper. Baseline and week-one sample titles were matched by shared numeric prefix; treatment arms came from follow-up sample characteristics. All 32 follow-up specimens matched a unique baseline. The within-person endpoint was week-one minus baseline expression. A two-sided Welch comparison of changes quantified the between-arm difference; exponentiating the log₂ difference gave the ratio of geometric mean fold changes.

## 3. Results I — Clinical association and candidate context

### 3.1 Initial ACQ association and cross-cohort uncertainty

| Cohort and group | n | Spearman ρ | 95% paired bootstrap interval |
|---|---:|---:|---|
| GSE89809, all asthma | 38 | −0.536 | −0.709 to −0.287 |
| GSE89809, severe subset | 11 | −0.032 | −0.731 to +0.625 |
| GSE143303, severe biopsy | 42 | +0.294 | −0.016 to +0.558 |

In the full brushing cohort, higher ACQ tended to accompany lower SERPINB2 expression, contrary to a simple expectation that worse control necessarily means higher expression of this candidate. Restricting to severe brushings yielded a near-zero estimate; severe biopsies yielded a positive but uncertain estimate. Both severe-only intervals included zero. Thus no consistent generalizable association was demonstrated across comparable severity labels.

![Figure 1. Committed cohort comparison plot. Each panel uses its own specimen and cohort; the severe brushing subset is contained in the full brushing cohort. The dotted ACQ 2.0 line is illustrative; correlations use the full score range.](../../results/2026-12-01-serpinb2/serpin.png)

**Annotation 04 — student reasoning (AI-assisted synthesis).** The student recognized that tissue collection and patient classification differed and considered it premature to reject the hypothesis solely because the signs differed. The student noted that the biopsy interval lies inside the wide severe-brushing interval and proposed examining additional datasets.

**Scientific qualification.** Overlapping intervals do not prove equivalence and are not a formal test of the difference between correlations. Noncomparability is not evidence supporting the hypothesis. Tissue composition, eligibility, assays, drug exposure and unresolved ACQ versions/timing limit interpretation. Both uncertain estimates must be retained.

### 3.2 Severity group differences

| Recorded severity | n | Median ACQ | Median SERPINB2 log₂ signal | Within-group ρ |
|---|---:|---:|---:|---:|
| Mild | 14 | 0.655 | 5.853 | +0.425 |
| Moderate | 13 | 1.286 | 5.590 | −0.669 |
| Severe | 11 | 2.714 | 3.746 | −0.032 |

Median expression was lower in the more severe groups, while median ACQ was higher. The within-group correlations differed in direction and magnitude, showing why a pooled association should not be treated as an individual severity-classification rule. These small subgroup estimates are descriptive.

The next analysis retained the same 38 observations rather than merely dropping the mild and moderate groups.

| Estimator, GSE89809 (n=38) | Estimate | 95% stratified bootstrap interval |
|---|---:|---|
| Pooled Spearman | −0.536 | −0.709 to −0.322 |
| Severity-centered rank correlation | −0.310 | −0.569 to +0.022 |
| Centered minus pooled | +0.226 | +0.078 to +0.438 |

The association weakened by 0.226 correlation units (about 42% of its original magnitude), remaining negative. The paired difference interval excludes zero in this analysis, while the centered interval includes zero. This supports a contribution from between-group rank differences to the pooled pattern, not a causal effect of severity or a validated marker. The pooled intervals in Sections 3.1 and 3.2 differ because the bootstrap designs differ.

**Annotation 03 — student reasoning (AI-assisted synthesis).** Seeing the coefficient move toward zero, the student asked whether SERPINB2 might be relevant to severity. After reviewing actual group medians, the student recognized the lower expression in severe asthma and hypothesized that expression might relate differently to symptom control across groups. The student then considered corticosteroid exposure as an alternative explanation and proposed a within-severity controlled comparison.

**Scientific qualification.** Earlier guided discussion used a hypothetical higher-severe-expression example; this was an AI question-design error, not an observed result. The student corrected the interpretation using the actual table. The observed within-group coefficients do not establish stronger association in mild asthma. Group medians cannot establish individual progression or classification performance.

### 3.3 Corticosteroid exposure and phenotype

| GSE89809 treatment stratum | n | Spearman ρ |
|---|---:|---:|
| Recorded inhaled corticosteroid (ICS) dose >0 | 25 | −0.56 |
| Recorded ICS dose =0 | 13 | +0.35 |
| Recorded oral corticosteroid (OCS) dose =0 | 35 | −0.45 |

All 13 zero-ICS records were labeled mild. The OCS restriction overlaps the ICS groups. Severity and medication exposure are therefore difficult to disentangle. GSE143303 supported phenotype comparisons instead of equivalent drug strata: eosinophilic (n=20, ρ=+0.23), paucigranulocytic (n=15, ρ=+0.39), and neutrophilic (n=7, ρ=+0.50). These small groups give imprecise exploratory estimates. Neither analysis isolates drug effects.

The possibility that steroid exposure influences SERPINB2 provided a reason to investigate a separate longitudinal trial, rather than treating the cross-sectional pattern as a demonstrated medication mechanism.

## 4. Results II — Molecular response to fluticasone

GSE4302 supplied paired expression data from a published placebo-controlled trial. A harmonized mild/moderate/severe analysis was not feasible, so the treatment comparison used the eligible complete pairs without inventing severity labels.

| Arm | Complete pairs | Baseline mean log₂ | Week-one mean log₂ | Mean change | Geometric mean fold change |
|---|---:|---:|---:|---:|---:|
| Fluticasone | 19 | 8.859 | 7.536 | −1.324 | 0.400 |
| Placebo | 13 | 8.466 | 8.674 | +0.208 | 1.155 |

The fluticasone-minus-placebo difference in mean changes was **−1.532 log₂ units** (95% Welch CI −2.191 to −0.872; two-sided p=0.00004796). The ratio of geometric mean fold changes was **0.346** (95% CI 0.219 to 0.546), corresponding to a 65.4% smaller fold change relative to placebo. This concerns the expression signal, not a 65.4% improvement in asthma symptoms.

The reanalysis agrees with the direction reported by Woodruff et al. (2007) [2] in the same trial. It is a reproduction of a known molecular response, not independent trial validation.

### 4.1 Does molecular response correspond to clinical benefit?

| Published Woodruff et al. result within fluticasone arm | Pearson r | P |
|---|---:|---:|
| Baseline qPCR SERPINB2 vs week-four FEV₁ improvement | +0.53 | 0.027 |
| Week-one qPCR expression change vs week-four FEV₁ improvement | −0.62 | 0.010 |
| Week-one qPCR expression change vs week-eight FEV₁ improvement | −0.65 | 0.009 |

These figures come from the original paper, not our paired microarray calculation. They were checked against an accessible copy of the main text in the December 16 audit. Original supplemental material and linked patient-level clinical outcomes were not verified. No individual ACQ or FEV₁ change was available in our paired table.

**Annotation 05 — student reasoning (AI-assisted synthesis).** The student recognized that expression decreased more in the steroid arm than in placebo, then asked whether this decline accompanied actual clinical improvement. After reviewing published FEV₁ correlations, the student considered them encouraging but insufficient to establish overall treatment success or predict differential benefit without a corresponding comparator analysis.

**Scientific qualification.** The trial did have a placebo arm; it is the published clinical correlations that were reported within the treated arm. FEV₁ is a meaningful lung-function endpoint but does not measure all symptoms or exacerbations. A predictive biomarker requires testing whether baseline expression modifies clinical benefit relative to a comparator, followed by external validation. Our study cannot perform that test.

## 5. Results III — Robustness and verification

On December 15, the student-directed follow-up tested whether one influential record drove attenuation in GSE89809. The same estimators were recalculated after omitting each of the 38 records in turn.

| Statistic | Full 38 | Minimum of omissions | Maximum of omissions | Sign reversals |
|---|---:|---:|---:|---:|
| Pooled Spearman | −0.5357 | −0.5700 | −0.5014 | 0 |
| Severity-centered | −0.3097 | −0.3637 | −0.2460 | 0 |
| Centered minus pooled | +0.2260 | +0.1996 | +0.2696 | 0 |

All **38 of 38 omissions** retained attenuation. Both correlations remained negative in every omission. This establishes robustness to a single-record deletion in the observed table, not certainty that the population association is negative. The omission range is not a confidence interval.

![Figure 2. Committed single-record omission estimates. Every point represents the 37 remaining records, not a new patient cohort.](../../results/2026-12-15-serpinb2-sensitivity/correlations.svg)

![Figure 3. Committed attenuation plot. Centered minus pooled stays positive across the 38 omissions.](../../results/2026-12-15-serpinb2-sensitivity/attenuation.svg)

**Annotation 06 (Q6-1 through Q6-5) — student reasoning (AI-assisted synthesis).** The student understood that omitting one observation tests how strongly each record can influence the correlation. Initially uncertain about severity centering, the student learned that subtracting group mean ranks expresses observations relative to their own severity category. The student distinguished robustness from replication after all 38 deletions preserved attenuation, and distinguished bootstrap resampling with replacement from single deletion. The student revised an initially excessive predictive-biomarker conclusion to describe SERPINB2 as a candidate requiring further clinical evidence.

**Scientific qualification.** A single patient has no individual correlation coefficient. Single deletion does not improve accuracy automatically; the 38 overlapping subsets are not independent experiments. The centered bootstrap interval includes zero because it estimates uncertainty under a different sampling procedure. There is no contradiction between robust attenuation in the observed records and uncertain population association.

### 5.1 Consistency audit (December 16)

An AI-assisted independent implementation of average-tie ranks, correlation, centering and single deletion recalculated the committed point estimates. Trial mean changes were independently recalculated from baseline and follow-up columns. All 80 cross-sectional accessions were distinct, the 32 trial labels were distinct, and stored changes matched follow-up minus baseline. The results agreed with the committed tables; the sensitivity implementation also checked against SciPy and least-squares residuals and generated identical outputs on consecutive runs.

The audit started from committed tables, not a fresh GEO extraction. It did not independently verify all participant linkage, original supplements, bootstrap/Welch intervals or missing clinical outcomes. No new statistical analysis was undertaken in preparing this report.

## 6. Discussion and conclusion

### 6.1 What the evidence shows

The strongest finding of the clinical component is not that SERPINB2 accurately measures asthma severity. Rather, the pooled negative ACQ association was sensitive to recorded severity-group composition: centering ranks reduced its magnitude, and this attenuation survived every single-record deletion. Severe-only estimates did not establish generalizability across cohorts. Treatment-related expression changes were clear in the separate complete-pair comparison, reproducing a known direction in the same trial.

The cross-sectional and treatment results can motivate common questions about expression and medication exposure, but neither demonstrates that medication caused the observed cross-sectional pattern or that molecular decline causes symptom improvement. A gene's expression may reflect disease biology, treatment, tissue composition or other factors.

### 6.2 Evidence boundaries and limitations

| Supported | Not established |
|---|---|
| Negative pooled ACQ association in GSE89809 | A generalizable direction or causal disease mechanism |
| Attenuation with severity-centered ranks and all single deletions | Severity as the isolated explanation or population certainty |
| Descriptive differences across the two severe cohorts | Biological reversal, equivalence or successful replication |
| Fluticasone-associated molecular expression decline in GSE4302 | Individual clinical improvement, clinical prediction or a new independent trial |

Principal limitations include small samples and subgroup sizes; post hoc gene selection and follow-up on the same observations; nonharmonized tissues, eligibility, assays, ACQ versions/timing and severity definitions; intertwined treatment and severity; and exclusion of ten trial participants outside the complete-pair analysis. No linked clinical endpoint was available in the trial table. The project did not perform exhaustive novelty review, new cohort validation, or raw-data re-extraction. Its reported intervals do not correct for the exploratory selection of this candidate.

### 6.3 Relationship to previous research

SERPINB2, its response to corticosteroids, and gene-expression associations with ACQ were investigated in earlier work [2–4,8–9]. Accordingly, the contribution of this capstone is the specific documented exploratory question and sequence of secondary analyses: severity-centered comparison, single-record robustness, cross-cohort uncertainty and complementary same-trial molecular reanalysis. These are not claims of first discovery. The literature search was targeted and nonsystematic.

**Conclusion.** Airway SERPINB2 merits further study as an exploratory molecular candidate. The examined data show context dependence in its association with asthma control and a treatment-associated expression change, but do not validate it as a diagnostic, monitoring or predictive clinical biomarker. Preserving inconsistent evidence is central to the scientific conclusion.

## 7. Student research reflection

The following sections are AI-assisted English paraphrases of the student's own guided responses, not independently student-written English or new research evidence. Scientific qualifications are separated above; verbatim Korean originals and existing student-authored English are retained in the repository.

### Annotation 07-2 — Change in perspective

The student was surprised by the number of genes and interacting biological variables. Before the project, scientific papers' frequent qualifications seemed puzzling; examining actual data made the student appreciate why firm conclusions are difficult. Learning correlation, considering biomarker thresholds and seeing estimates change under different severity conditions developed a habit of looking first for limitations, uncertainty and additional ways to test an interpretation. Respect for earlier researchers grew as the complexity of even a single candidate gene became apparent.

### Annotation 07-3 — Most important lesson

The student would advise their earlier self to keep trying when the project feels unclear. Unsuccessful attempts and changing questions are part of research learning, rather than simply wasted effort. Bringing an intermediate result to a teacher after trying to understand it personally preserves the opportunity to develop independent judgment.

Unlike reading a completed paper, directing this project required repeatedly asking why results appeared, learning difficult concepts and deciding which questions followed from the evidence. The student felt proud of completing a tangible result and identified personal curiosity as a central contribution. Even when AI is used, researchers must understand where data came from, what results mean, which claims are unsupported and what further checks are possible. Student leadership of the question does not imply independent coding or absence of teacher and AI support.

## 8. Future investigation — Student's development goals

**Annotation 07-4 (AI-assisted student synthesis).** Because collecting experimental patient data directly is difficult as a high-school student, the student wants to reproduce the present analysis personally, verify it more thoroughly, and develop a clearer characterization of SERPINB2 beyond its current candidate status. The student wants to ask whether SERPINB2 was the best gene to select, investigate individual gene relationships with asthma, study longitudinal expression for exacerbation prediction, and explore molecular patient classification. The long-term aspiration is faster and more precise treatment with fewer adverse effects.

The following roadmap translates those aspirations into testable future work. It is a proposed plan, not a statement of accomplished research.

| Proposed direction | Evidence and next step | Evaluation boundary |
|---|---|---|
| Personal reproducibility | Re-extract GEO matrices and sample metadata; independently implement rank, bootstrap and paired analyses; compare outputs | Agreement measures reproducibility, not external validation |
| Candidate comparison | Define intended biomarker use; prespecify SERPINB2, POSTN, CLCA1 and justified alternatives; compare on a held-out cohort | Prevent leakage, report uncertainty and multiple-testing considerations |
| Severity and medication | Seek comparable cohorts with treatment histories and harmonized severity and ACQ; examine within-stratum or ethically appropriate controlled comparisons | Do not attribute observational associations to a causal mechanism |
| Clinical response | Obtain linked baseline marker and outcomes in both treatment arms; test treatment-by-marker interaction using ACQ and FEV₁ | Clinical benefit prediction requires comparator and external validation |
| Exacerbation prediction | Obtain longitudinal expression, event dates and clinical covariates; establish a prediction horizon and patient-level train/test split | Assess calibration, discrimination and prospective or external performance |
| Molecular subtyping | Explore multi-gene patterns, stability of clusters, independent replication and association with clinically relevant outcomes | Molecular classification must demonstrate utility and safety before clinical use |

The proposed studies would require appropriate data governance, source permissions, and school or competition review where applicable. No new patient contact or therapeutic recommendation is proposed for this submission. Side-effect-free treatment cannot be promised.

## 9. Contributions, ethics and reproducibility

**Student:** Chanyoung Kang directed research questions and hypotheses, selected the scope and candidate, raised questions about severity, medication, comparability and clinical benefit, and interpreted results through guided discussion.

**Teacher:** Initial scaffolding and repository framework were provided according to the student's retrospective account.

**AI assistance:** Guided literature explanation; data extraction and analysis implementation; statistical calculations, figures, consistency checks, English paraphrasing and report drafting. The final narrative and proposed roadmap wording were AI-assisted. The report must not be represented as independently student-written. Outstanding student-authored English reflections (01–05, Q6-1/2, 07) were deferred until after the December 22 presentation; this report does not replace them.

This project used existing public data and did not recruit or identify patients. Public availability alone does not establish exemption from every institutional or competition requirement. Data reuse conditions and required review should be confirmed before any external submission. No clinical diagnostic or treatment tool was developed.

### Reproducibility record

The repository preserves the research decisions, code, processed tables, original annotations and previous scope in archives. The evidence baseline for this report is commit 78d28d7, dated December 18. Reproduction instructions, dependencies and source download locations are documented with each analysis. The GSE4302 compressed matrix checksum is recorded in the trial README.

| Analysis | Committed evidence and implementation |
|---|---|
| Clinical ACQ / severity | [Results and reproduction instructions](../../results/2026-12-01-serpinb2/README.md); [summary.csv](../../results/2026-12-01-serpinb2/summary.csv); [patients.csv](../../results/2026-12-01-serpinb2/patients.csv); [severity analysis](../../results/2026-12-01-serpinb2/severity-check.md) |
| Treatment trial | [Trial analysis, paired values and script](../../results/2026-12-02-gse4302-serpinb2/README.md) |
| Single-record check | [Sensitivity analysis, script, tables and figures](../../results/2026-12-15-serpinb2-sensitivity/README.md) |
| Verification | [Consistency audit](../research/2026-12-16-research-consistency-audit.md); [severity comparability](../research/2026-12-02-severity-comparability.md) |
| Research history | [Changelog](../PROJECT_CHANGELOG.md); [October 27 decision](../decisions/DECISION-2026-10-27-reproduction-to-independent-research.md); [December 1 decision](../decisions/DECISION-2026-12-01-serpinb2.md) |
| Student reasoning | [Annotations 01–07](../../research/student-investigations/2026-12-16-student-annotations.md); [Korean originals](../../research/student-investigations/student-original-responses-ko.md); [student-authored English](../../research/student-investigations/student-written-reflections-en.md) |

## References

1. Christenson SA et al. (2015). Asthma–COPD overlap: clinical relevance of genomic signatures of type 2 inflammation in chronic obstructive pulmonary disease. *American Journal of Respiratory and Critical Care Medicine*. [doi:10.1164/rccm.201408-1458OC](https://doi.org/10.1164/rccm.201408-1458OC).
2. Woodruff PG et al. (2007). Genome-wide profiling identifies epithelial cell genes associated with asthma and with treatment response to corticosteroids. *PNAS*, 104, 15858–15863. [doi:10.1073/pnas.0707413104](https://doi.org/10.1073/pnas.0707413104).
3. Woodruff PG et al. (2009). T-helper type 2-driven inflammation defines major subphenotypes of asthma. [PMID 19483109](https://pubmed.ncbi.nlm.nih.gov/19483109/).
4. Kuo CS et al. (2017). U-BIOPRED airway molecular phenotyping study. [doi:10.1164/rccm.201512-2452OC](https://doi.org/10.1164/rccm.201512-2452OC).
5. NCBI GEO. [GSE89809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809); [source study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805998/).
6. NCBI GEO. [GSE143303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303); [source study](https://doi.org/10.1111/cea.13986).
7. NCBI GEO. [GSE4302](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4302).
8. Bhakta NR et al. (2013). Three-gene type 2 expression metric study. [PMID 23866775](https://pubmed.ncbi.nlm.nih.gov/23866775/).
9. Published coexpression analysis of GSE89809 (2021). [doi:10.1186/s12920-021-00892-4](https://doi.org/10.1186/s12920-021-00892-4).
10. DICS College Counseling. (2026, October 12). *G11 Pre-Med Research Capstone Guide* (school-provided planning document).

Literature-review provenance: [November 24 evidence matrix](../../research/literature/2026-11-24-initial-evidence-matrix.md) and [December 16 consistency audit](../research/2026-12-16-research-consistency-audit.md). Published findings are cited separately from project calculations. Full original supplements and exhaustive novelty verification were not completed.

