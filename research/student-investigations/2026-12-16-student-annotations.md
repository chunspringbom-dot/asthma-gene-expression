# Student annotations — December 16, 2026

These notes distinguish the student's responses in the guided discussion (translated and paraphrased from Korean) from subsequent scientific feedback. AI assisted in English drafting and checking; the student did not independently write the English wording. The notes are a record of learning, not a claim that every scientific qualification originated with the student.

## Authorship workflow (December 17)

See [original Korean responses](student-original-responses-ko.md), [student-written English reflections](student-written-reflections-en.md) and [workflow guide](README.md). English reasoning in this annotation file remains AI-assisted paraphrasing, not student-authored English. The student will write separate English reflections after the guided discussion.

## Evidence-grounded question policy (December 16 correction)

The student requested that future annotation questions use actual study data rather than invented examples. Before asking, inspect the relevant committed table or source, identify the cohort, denominator, endpoint, units and uncertainty where applicable, and distinguish observed results, published findings and hypotheses. Do not present hypothetical values as research evidence. Preserve original student answers; mark revised questions unanswered until the student responds. Ask one question at a time in discussion.

## 01 — Research motivation

**Student reasoning.** Symptoms have underlying causes. I wondered whether differences in gene expression could help explain why people with similar symptoms might need different medicines.

**Scientific feedback.** Similar symptoms need not imply identical biological mechanisms. Expression is not equivalent to inherited genetic variation, and expression–symptom associations cannot establish causality or recommend a drug. This is the motivating hypothesis, not a demonstrated clinical result.

## 02 — Candidate selection

**Student reasoning.** During the initial exploration, SERPINB2 appeared to show a more consistent directional pattern than other genes, which made me want to investigate it in greater depth.

**Scientific feedback.** This records the student's recollection, not a verified quantitative ranking of candidate genes. The [December 1 decision](../../docs/decisions/DECISION-2026-12-01-serpinb2.md) records that initial patterns were already known. Selection was exploratory, not prespecified. Subsequent estimates did not establish consistent direction across all cohorts.

## 03 — Severity adjustment

**Student reasoning.** I noticed that the correlation moved in the positive direction after considering severity. I wondered whether differences in expression across severity groups might make SERPINB2 relevant to disease severity. In the hypothetical example where mild and severe expression distributions overlap, a higher tendency in one group could suggest association but would not allow accurate individual classification.

**Scientific feedback.** The coefficient moved from −0.536 to −0.310 and remained negative. The actual GSE89809 group median expression signals (mild 5.853, moderate 5.590, severe 3.746 log2) show a lower, not higher, median in the severe group. The higher-severe example was hypothetical. Group comparisons are descriptive and do not establish causation, classification performance or a treatment-independent marker. The centered interval includes zero; all 38 single-record omissions retained attenuation, which is a robustness check rather than independent validation. See [severity analysis](../../results/2026-12-01-serpinb2/severity-check.md) and [sensitivity check](../../results/2026-12-15-serpinb2-sensitivity/README.md).

**Question-design correction (AI responsibility).** The assistant previously used hypothetical higher expression in severe asthma despite an existing table showing the opposite median ordering. The student's reasoning about overlapping distributions was valid for the hypothetical example; it was not an interpretation of observed patient distributions. Retain that answer as historical reasoning, not a completed interpretation of the actual severity data.

**Revised student reasoning (December 16).** The student observed that median SERPINB2 expression was lower in more severe groups (5.853, 5.590 and 3.746 log2 units). The student hypothesized a negative association with severity and wondered whether expression might be more closely related to control in mild asthma. After considering recorded corticosteroid exposure and the GSE4302 treatment result, the student recognized that treatment could influence expression and proposed comparing severe asthma patients receiving corticosteroids versus placebo.

**Scientific feedback.** Within-group Spearman estimates were +0.425, −0.669 and −0.032, respectively; these do not establish a stronger association in mild asthma. Cross-sectional group medians do not show within-person disease progression. All 13 zero-ICS records were mild, limiting separation of severity and treatment exposure. A controlled comparison within severe asthma could investigate treatment effects; comparisons across severity strata, baseline and follow-up measurements, and ethical maintenance of necessary standard care would strengthen the design. No suitable additional dataset has yet been verified. These are proposed investigations, not completed analyses.

**Status:** Revised question answered; original hypothetical reasoning retained above for transparency.

## 04 — Cross-cohort comparison

**Student reasoning.** Tissue collection and classification criteria differed, so I did not consider the two cohorts equivalent populations. I thought it was premature to reject the hypothesis solely because the datasets disagreed.

**Scientific feedback.** Noncomparability limits interpretation but is not evidence in favor of the hypothesis. The negative pooled estimate did not persist in the severe-only brushing subset (−0.032); the severe biopsy point estimate (+0.294) was also uncertain. Both severe-only intervals include zero. Generalizability is not demonstrated, and the different signs should be reported without claiming a biological reversal.

**Revised student reasoning.** The student observed that the entire reported 95% interval for GSE143303 severe asthma (−0.016 to +0.558) lies within that of GSE89809 severe asthma (−0.731 to +0.625). The student concluded that these results alone cannot establish a difference between the cohorts and proposed testing additional datasets.

**Scientific feedback.** The point estimates have different signs (−0.032 and +0.294), but both intervals include zero. Interval overlap does not establish equivalence or replace a direct comparison of correlations. Additional comparable cohorts, with attention to tissue, severity definitions, ACQ measurement and treatment exposure, would help assess generalizability. No additional cohort has been verified in this annotation.

**Status:** Revised question answered.

## 05 — Steroid response

**Student reasoning.** Expression declined more in the steroid treatment group than in the placebo group. I thought this indicated a relationship between SERPINB2 and treatment, but I wanted to determine whether the expression decrease accompanied real clinical improvement.

**Scientific feedback.** Our analysis compared paired expression changes, not a subset selected for expression. It shows a treatment-associated molecular response in the same trial previously published by Woodruff et al. (2007). The paper reports qPCR expression-change correlations with FEV1 improvement at four weeks (r=−0.62, p=0.010) and eight weeks (r=−0.65, p=0.009), as well as a baseline-expression association at four weeks (r=+0.53, p=0.027). These are published within-treatment-arm findings, not our computed clinical results. FEV1 is lung function rather than a symptom score; linked individual FEV1 and ACQ measurements were not available in our table. A predictive biomarker would require evidence that pretreatment expression modifies clinical benefit relative to a comparator, followed by validation. See [trial analysis](../../results/2026-12-02-gse4302-serpinb2/README.md).

**Revised student reasoning.** The student considered the published findings supportive of a possible relationship between SERPINB2 and corticosteroid response, but argued that FEV1 improvement alone does not establish overall treatment success. The student also questioned whether a relationship observed in the treated group could justify a definitive conclusion without a corresponding comparator analysis.

**Scientific feedback.** The original trial did include placebo controls; the limitation concerns the reported within-fluticasone-arm clinical correlations, not absence of a placebo arm. FEV1 is an important objective lung-function outcome but does not capture all aspects of asthma control. A predictive biomarker requires testing whether baseline expression modifies clinical treatment benefit relative to placebo (a treatment-by-biomarker interaction), followed by validation. Our expression-only paired analysis cannot test that clinical interaction. No new clinical analysis was performed.

**Status:** Revised question answered.

## 06 — Sensitivity analysis (guided questions complete)

### Q6-1 — Purpose of leave-one-out analysis

**Student reasoning (AI-assisted paraphrase).** The student understood that omitting one patient at a time examines how much each observation influences the overall correlation, and wondered whether an influential observation could prevent the estimate from representing the dataset adequately.

**Scientific feedback.** A single observation does not have its own correlation coefficient. Leave-one-out analysis tests robustness rather than directly improving accuracy. Across all 38 deletions, attenuation persisted and neither correlation reversed sign.

### Q6-2 — Severity-centered ranks

**Initial student reasoning.** The student suspected that combining groups could strengthen the pooled negative association but explicitly acknowledged not understanding the implemented adjustment.

**Guided learning.** The assistant reopened the committed [script](../../results/2026-12-01-serpinb2/severity_check.py) and [patient table](../../results/2026-12-01-serpinb2/patients.csv). The method ranks both variables across all 38 observations, subtracts each severity group's mean rank separately for each variable, then correlates the residual ranks. For example, GSM2389949 had ACQ rank 34 minus severe-group mean 31 = +3; expression rank 21 minus severe-group mean 11.636 = +9.364.

**Revised student reasoning (AI-assisted paraphrase).** Subtracting the group mean rank expresses each observation relative to its own severity category, reducing the influence of between-group differences that might strengthen or weaken the pooled association.

**Scientific feedback.** This removes differences in group mean ranks, not all confounding; it retains all 38 observations. The estimate changed from −0.536 to −0.310. The attenuation does not establish a causal contribution of severity.

### Q6-3 — Single-observation robustness and external replication

**Student reasoning.** In the student's own English response (preserved verbatim in [English reflections](student-written-reflections-en.md#q6-3--student-authored-english-response-verbatim)), the student recognized that all 38 deletions preserved the direction of attenuation despite differences in magnitude, distinguished this finding from replication in other datasets, and hypothesized similar results under comparable methods.

**Scientific feedback.** All 38 leave-one-out analyses retained attenuation, with differences ranging from +0.1996 to +0.2696. This supports robustness to single-record deletion, not a quantified probability that one patient caused the result. Comparable methods may help replication but do not guarantee it; cohort composition, tissue, treatment and measurement conditions can also differ. No external replication was performed here.

### Q6-4 — Robustness versus statistical uncertainty

**Initial student reasoning.** The student was uncertain and suggested that the confidence interval might need to cover a wider range than the observed results.

**Guided learning.** The committed severity analysis uses 10,000 stratified bootstrap draws, sampling paired observations with replacement within each severity category while retaining group sizes of 14, 13 and 11. Leave-one-out instead removes exactly one of the 38 observations per iteration. The centered leave-one-out estimates range from −0.364 to −0.246, whereas the reported centered 95% bootstrap interval is −0.569 to +0.022.

**Revised student reasoning.** In the [student-authored English response](student-written-reflections-en.md), the student distinguished the purposes and sampling methods, recognized that bootstrap samples may repeat or omit observations, and concluded that the results do not contradict each other.

**Scientific feedback.** Leave-one-out assesses sensitivity to individual deletions; bootstrap estimates sampling uncertainty under its resampling assumptions. A bootstrap interval need not be wider or include zero in every analysis. Here the interval includes zero, so the adjusted population association's direction is not firmly established despite robustness to single deletion. No new analysis was performed. English terminology feedback was given separately without editing the original answer.

### Q6-5 — Evidence-limited conclusion

**Initial student reasoning.** The student initially described SERPINB2 as a biomarker capable of predicting steroid response, exceeding the available evidence.

**Revised student reasoning.** In the student's own English revision, preserved verbatim alongside the initial answer in [English reflections](student-written-reflections-en.md), the student described SERPINB2 as a candidate biomarker, summarized attenuation after severity adjustment and single-deletion robustness, noted expression reduction after steroid treatment, explicitly rejected a definitive predictive biomarker claim, and proposed investigation of other factors and symptom improvement.

**Scientific feedback.** GSE89809 pooled and severity-centered estimates were −0.536 and −0.310; both remained negative in all 38 single deletions, and attenuation persisted. This assesses robustness, not proof; the adjusted 95% bootstrap interval (−0.569 to +0.022) includes zero. Severe-only cross-cohort estimates did not establish a consistent association. In GSE4302, mean expression change was −1.324 log2 in fluticasone versus +0.208 in placebo; the comparison is a molecular endpoint and does not establish clinical prediction. Published FEV1 correlations are separate evidence. The student's reference to additional analysis describes a student-directed, AI-implemented analysis, not independent coding. Future symptom linkage and other explanatory factors remain proposed work.

**Status:** Q6-1 through Q6-5 answered; scientific qualifications recorded. Student-authored English reflections for earlier questions remain pending. No new analysis was conducted. Continue the actual-data questions in the [December 15 handoff](../../docs/handoffs/2026-12-15-final-verification-to-student-annotation.md). Distinguish single-record robustness from bootstrap uncertainty and external replication.

## 07 — Personal research synthesis (December 18, 2026)

**Authorship:** All four questions were answered by the student in Korean. The [verbatim Korean responses](student-original-responses-ko.md#07--final-synthesis-december-18-2026) are the primary record. The English paragraphs below are AI-assisted paraphrases, not student-written English. Scientific feedback and qualifications are explicitly separate. No new analyses or findings were generated in this session.

### 07-1 — Initial thinking and research motivation

**Student reasoning (AI-assisted paraphrase).** The student recalls starting with very limited knowledge of asthma, gene-expression biomarkers, correlation, statistical methods, and GitHub, and using a repository framework initially supplied by the teacher. Reading a paper on COPD and asthma-like features prompted curiosity about whether patients could show patterns of gene expression related to clinical differences. The student wondered whether conventional disease labels, many of which were established before modern molecular knowledge, could be supplemented by molecular subtyping to help clinicians choose more timely and accurate treatments. The student expected distinct underlying problems even among people sharing an asthma diagnosis, while assuming similar symptoms and severity would often lead to similar medications. The student retrospectively places the formation of this research interest around the October 27 discussion about whether reading and reproducing previous research was valuable.

**Scientific and historical feedback.** Phenotypes are observable features; endotypes are mechanistically defined subtypes, and precision medicine can incorporate more than molecular data. Molecular information may complement rather than replace existing disease classifications. Asthma diagnosis is not established by blood testing alone. Gene expression may reflect causes, consequences, treatment exposure, or other factors; reliable patient classification and improved clinical outcomes would require separate validation. The [October 27 decision](../../docs/decisions/DECISION-2026-10-27-reproduction-to-independent-research.md) and [timeline](../../docs/PROJECT_CHANGELOG.md) corroborate the questioning of reproduction and the staged shift toward independent questions; the exact personal motivation and its timing are retrospective student testimony, not independently documented as a finalized question on that date.

### 07-2 — Change in perspective

**Student reasoning (AI-assisted paraphrase).** The student was surprised by the number of genes and biological variables, and came to understand why scientific papers frequently qualify their conclusions. Learning about correlation, difficulty of defining biomarker thresholds, and changes in estimates when considering severity fostered respect for earlier researchers. The student reports developing a habit of considering limitations, uncertainty, and possible additional checks when interpreting a result.

**Scientific feedback.** Qualified language should match the strength of evidence; an association is not a causal finding or a validated clinical prediction. Gene expression does not universally decrease with symptom improvement; different genes can change in different directions or not change. The committed GSE89809 results (38 records, pooled Spearman −0.536, severity-centered rank correlation −0.310, severe-only −0.032) illustrate how analytic method and sample selection affect estimates. The adjusted 95% bootstrap interval includes zero, and the attenuation does not establish severity as a causal explanation. These are existing results, not new computations in this session.

### 07-3 — Most important lesson

**Student reasoning (AI-assisted paraphrase).** The student would advise their earlier self to keep trying when the project feels unclear, to treat uncertainty and unsuccessful attempts as part of the learning process rather than simply failure, and to bring intermediate work to the teacher after trying to understand it personally. Unlike reading a completed paper, directing a research project required repeatedly asking why, engaging with difficult concepts, and interpreting unfamiliar results. The student felt proud of the resulting work and sees personal curiosity and question formation as the central contribution. Even when using AI, the student emphasizes understanding the context, meaning and limitations of data, and identifying possible checks and extensions.

**Feedback.** Curiosity, persistence, seeking feedback after an independent attempt, and critically examining unexpected results are valuable. The student must also take responsibility for understanding the methods and checking the interpretation and validation rather than delegating those judgments entirely to AI. In this project, the teacher provided initial structural guidance; the student directed questions, hypotheses, interpretation and follow-up proposals; AI assisted with explanations, analysis implementation, calculations and documentation. Student ownership of research direction is not a claim of independent coding or unassisted analysis. The student's account of working independently describes an approach to learning, not absence of teacher or AI support.

### 07-4 — Future investigation

**Student reasoning (AI-assisted paraphrase).** Because collecting experimental data personally is difficult as a student, the student wants to independently reproduce and verify the existing analysis in the future, characterize SERPINB2 beyond its present status as a candidate biomarker, and ask whether it is the best candidate compared with other genes. The student also wants to investigate longitudinal gene-expression changes and asthma exacerbation prediction, gene-specific relationships with asthma, and molecular patient classification, with the long-term aspiration of faster, more precise treatment and fewer adverse effects.

**Scientific feedback.** Secondary data analysis can be an active research contribution; personal reproduction and independent cohort validation are distinct goals. A biomarker's suitability depends on a prespecified purpose, comparator, clinical endpoint and validation design. Exacerbation prediction would require longitudinal linked measurements and prospectively or externally validated predictive performance. Molecular classification requires clinical utility and validation; the current project does not establish this or side-effect-free treatment. Future hypotheses should be tested, not presumed true. None of these proposed extensions has been completed or authorized as part of the current submission.

**Status (December 18):** Annotation 07-1 through 07-4 answered in Korean; guided annotations 01–07 are complete. The student reported that the planned 15-minute Annotation 07 block took approximately 60 minutes, exhausting the Friday research budget. At the student's instruction, all remaining student-authored English reflections (01–05, Q6-1/2, and 07) are explicitly deferred until after the December 22 presentation, not waived or AI-generated. The current priority is the final report, PDF, five-minute presentation and defense. See [roadmap v1.8](../../docs/PROJECT_ROADMAP.md) and [December 18 handoff](../../docs/handoffs/2026-12-18-annotation-complete-to-final-deliverables.md).

The [research consistency audit](../../docs/research/2026-12-16-research-consistency-audit.md) contains the AI-assisted evidence synthesis. The separate five sensitivity-plot interpretation questions in the [December 15 handoff](../../docs/handoffs/2026-12-15-final-verification-to-student-annotation.md) are not all answered by this record; address outstanding defense topics during the rehearsal if time allows.
