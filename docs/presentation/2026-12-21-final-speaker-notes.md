# Final presentation — speaker notes

Chanyoung Kang | DICS Grade 11 Capstone | December 22, 2026

Updated December 21, 2026, to match the 34-slide [Google Slides presentation](https://docs.google.com/presentation/d/1D1hjEZ8p7aCiWpxMNN7dimzxu04UlQX0Y_q-XvBxSrY/edit). The script is an AI-assisted preparation aid for the student's own delivery. Approximately 1,470 spoken words; allow additional time for transitions and figures. The December 20 notes remain the historical 17-slide HTML draft.

## Evidence

- [Final research report](../reports/2026-12-20-final-research-report.md)
- [Student annotations](../../research/student-investigations/2026-12-16-student-annotations.md)
- [Christenson et al. (2015)](https://doi.org/10.1164/rccm.201408-1458OC)
- [Woodruff et al. (2007)](https://doi.org/10.1073/pnas.0707413104) and [Woodruff et al. (2009)](https://pubmed.ncbi.nlm.nih.gov/19483109/)
- [Severity analysis](../../results/2026-12-01-serpinb2/severity-check.md), [treatment analysis](../../results/2026-12-02-gse4302-serpinb2/README.md), and [sensitivity analysis](../../results/2026-12-15-serpinb2-sensitivity/README.md)

## Slide 1 — SERPINB2 Expression in Asthma

Hello, I'm Chanyoung Kang, a grade 11 student. Today I'll share how I developed my own research question and investigated the relationship between asthma control, SERPINB2 expression, and corticosteroid treatment.

## Slide 2 — I didn't know where to start

In October, I had very little experience with research. Scientific papers, GitHub, and using AI effectively were all unfamiliar to me. I needed to learn how to approach a scientific problem.

## Slide 3 — Just do it

I started by reading a paper one paragraph at a time, looking up unfamiliar terms and writing down what I understood. I hoped that this process would eventually help me find a meaningful research question.

## Slide 4 — Looking for a direction

Even when I understood individual paragraphs, I still wondered what I was trying to discover. I realized that reading alone was only the beginning of the process.

## Slide 5 — Every research project begins with a question

My teacher encouraged me to begin with a question of my own. That advice changed my approach. I began looking for something I genuinely wanted to understand in the paper I was reading.

## Slide 6 — The paper that gave me a question

Christenson and colleagues studied COPD, or chronic obstructive pulmonary disease, which causes persistent airflow limitation. They investigated whether some COPD patients also showed a pattern of gene activity associated with asthma. Asthma involves airway inflammation and variable airway narrowing, which can cause coughing, wheezing and difficulty breathing.

## Slide 7 — Same Disease, Different Biology?

The researchers found variation in the type 2 signature among COPD patients, and higher scores were associated with poorer lung function. A signature is a pattern of activity across genes. This suggested to me that patients with the same diagnosis can have different molecular characteristics. Could something similar happen in asthma?

## Slide 8 — My own research question

Gene expression means how actively a gene's information is used to produce RNA or other gene products. In this project I measured RNA expression signals from airway samples. I wondered whether differences in gene expression could help explain clinical differences between people with the same asthma diagnosis.

## Slide 9 — What is ACQ?

To compare clinical control, I used the Asthma Control Questionnaire, or ACQ. It measures recent asthma control over the previous week. Scores range from zero to six, with higher scores indicating poorer control. Control describes how well asthma is managed at a given time, which is different from severity.

## Slide 10 — Similar ACQ scores = Similar gene expression?

On November 25, I focused on asthma because GSE89809, a public dataset, had airway expression measurements paired with ACQ scores. My question was whether patients with similar scores also showed similar gene expression.

## Slide 11 — Choosing a criterion

There are thousands of genes in an expression dataset. I needed a biological criterion to decide which genes were worth investigating.

## Slide 12 — Narrowing the candidate genes

I decided to focus on genes related to type 2 inflammation, a well-studied immune pathway in asthma. This gave me a starting point based on previous research.

## Slide 13 — Allergens and airway epithelium

Allergens such as pollen or dust mites can trigger responses in the airway epithelium, the layer of cells lining the airway. These cells can release signals such as TSLP, IL-25 and IL-33. These signals help activate immune pathways involving Th2 cells and ILC2s. This is one pathway involved in asthma, and not every patient has the same inflammatory pattern.

## Slide 14 — What is Type 2 inflammation?

Th2 cells and ILC2s produce signaling proteins called cytokines. IL-4 promotes IgE production, IL-5 supports eosinophils, a type of immune cell, and IL-13 can increase mucus production and influence gene expression in airway cells. IL-13 is especially relevant to the genes I studied.

## Slide 15 — IL-13-responsive genes

Previous studies by Woodruff and colleagues identified three airway epithelial genes that respond to IL-13: POSTN, CLCA1 and SERPINB2. Their expression can provide information about this inflammatory pathway. I used these genes as candidate markers, without directly measuring cytokine levels.

## Slide 16 — Why SERPINB2?

During my initial exploration, SERPINB2 appeared to show a more consistent expression pattern than the other candidates, so I decided to investigate it more deeply. I chose it after seeing the initial data. This was an exploratory decision, and I have not established that it is the best candidate.

## Slide 17 — What is correlation?

Correlation describes the direction and strength of an association between two variables. A positive value means they tend to increase together, while a negative value means one tends to decrease as the other increases. A value near zero means little monotonic association. I used Spearman correlation, which compares the ranks of the values and ranges from minus one to plus one. Correlation alone cannot establish causation.

## Slide 18 — What did I actually measure?

Each dot represents a sample record. The horizontal axis shows ACQ and the vertical axis shows SERPINB2 expression. I calculated Spearman correlation using the full available ACQ range. The dotted line at ACQ 2.0 is a reference from my initial question. I did not test variation within separate ACQ bins.

## Slide 19 — The result went against my prediction

I expected higher expression to accompany poorer asthma control. Instead, in 38 airway brushing records, the correlation was minus 0.536. As ACQ increased, SERPINB2 expression tended to decrease. That unexpected direction made me investigate what else might influence the relationship.

## Slide 20 — Did the severe asthma groups agree?

I compared 11 severe asthma brushing records from GSE89809 with 42 severe asthma biopsy records from GSE143303. The estimates were minus 0.032 and plus 0.294. Both 95 percent confidence intervals included zero, so the direction was uncertain. The studies also used different tissue samples and eligibility criteria. I could not establish a reversal or a consistent relationship across cohorts.

## Slide 21 — How much did severity matter?

Severity concerns the treatment required to control asthma, while ACQ measures recent control. To account for recorded group differences, we ranked both variables and subtracted the mean rank within each severity group, retaining all 38 records. The correlation weakened from minus 0.536 to minus 0.310. Its confidence interval crossed zero. This suggests group differences contributed to the pooled association, but does not establish severity as the cause.

## Slide 22 — Could one record explain the shift?

To check whether one unusual record drove this change, we repeated the analysis 38 times, removing a different record each time. In every case the association weakened after severity centering. This shows the attenuation was robust to deleting any single record in this dataset, although it cannot establish external validity.

## Slide 23 — Could steroid use explain the pattern?

Inhaled corticosteroids, or ICS, reduce airway inflammation. All 13 records with a recorded ICS dose of zero belonged to the mild asthma group. Severity and medication exposure overlapped, making their effects difficult to separate. I therefore examined a separate placebo-controlled treatment dataset.

## Slide 24 — What changed after one week of treatment?

GSE4302 contained 32 complete before-and-after pairs: 19 treated with fluticasone, an inhaled corticosteroid, and 13 given placebo. A placebo is a comparison treatment without the active drug. The average log-two expression change was minus 1.324 in the treatment arm and plus 0.208 in the placebo arm. The difference was minus 1.532, with a confidence interval entirely below zero and a small p-value. This reanalysis reproduces the published molecular response in the same trial.

## Slide 25 — Can SERPINB2 predict treatment benefit?

A biomarker is a measurable biological indicator. SERPINB2 may be a candidate pharmacodynamic biomarker because its expression responded to treatment in this trial. A predictive biomarker would help identify which patients benefit more from one treatment than another before treatment begins. I have not established that predictive ability.

## Slide 26 — Did patients feel better?

Our paired expression table did not contain linked individual changes in ACQ or FEV1, the volume of air a person can forcefully exhale in the first second. The original publication reported some associations with lung function in the treated arm, but I could not independently test them using our table. A decline in gene expression alone does not establish clinical improvement.

## Slide 27 — Future Goals

This project answered some questions and raised several others. I want to build on the results through the following next steps.

## Slide 28 — Could I reproduce the results myself?

I directed the research questions and interpretation. AI assisted with code, calculations, figures and drafting. A consistency audit recalculated the committed results. My next goal is to independently rebuild the analysis myself from the original public GEO records and compare it with the saved outputs.

## Slide 29 — Future candidate comparison

I want to compare SERPINB2, POSTN and CLCA1 using predefined criteria, including whether a combined expression score performs better than an individual gene. I would then test the candidates in an independent dataset.

## Slide 30 — Could gene expression help predict attacks?

I also want to investigate whether expression changes before an asthma exacerbation, or a worsening of asthma symptoms. This would require repeated measurements, a defined prediction window and independent validation. Attack prediction remains a future research question.

## Slide 31 — Could several genes help define subgroups?

My longer-term research question is whether patterns across several genes can distinguish molecular subgroups within one diagnosis. I would need to verify that those subgroups can be reproduced and that they relate to meaningful clinical differences.

## Slide 32 — Could these subgroups guide treatment?

Ultimately, I want to know whether molecular information could help clinicians choose suitable treatments earlier and reduce unnecessary adverse effects. That would require studies comparing clinical benefits and harms across treatments and patient subgroups.

## Slide 33 — What Did I Learn?

This semester, I learned that clinical control and molecular activity may not move together in a simple way. SERPINB2 expression decreased with fluticasone relative to placebo in the reanalyzed trial. However, clinical improvement and treatment prediction remain unverified in our analysis. This brings me back to my original question: one disease can involve different biological characteristics. Thank you.

## Slide 34 — Thank You

Thank you for listening. The QR code links to my research repository, where you can find the report, analysis code and results. I welcome your questions.
