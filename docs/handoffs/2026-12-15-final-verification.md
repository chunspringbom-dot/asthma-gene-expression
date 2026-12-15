# Final Verification Handoff — December 15, 2026

Internal completion: December 20. Submission: December 23.
Repository: https://github.com/chunspringbom-dot/asthma-gene-expression

## Read first
README.md, docs/PROJECT_ROADMAP.md, docs/PROJECT_CHANGELOG.md, docs/RESEARCH_STORY.md, docs/handoffs/2026-12-02-serpinb2-analysis-to-presentation.md, results/2026-12-01-serpinb2/severity-check.md.

## Existing findings
GSE89809: 38 records (14 mild, 13 moderate, 11 severe). Pooled Spearman −0.536; severity-centered rank correlation −0.310 (95% bootstrap interval −0.569 to +0.022); difference +0.226. GSE143303: 42 severe biopsy records, correlation +0.29; tissue and eligibility limit comparability. GSE4302: 19 fluticasone and 13 placebo participants; difference in one-week expression change −1.532 log2 (95% CI −2.191 to −0.872). Same-trial reproduction of published molecular response, not clinical prediction.

## Work task
Locate original data and code; reproduce baseline estimates. Run 38 leave-one-out iterations, each removing one record and recomputing pooled ranks and severity-centered ranks with the original methodology. Record both correlations, adjusted minus pooled, and whether absolute magnitude attenuates. Report ranges, median difference, count and percentage of attenuation, sign reversals and influential records. Do not fabricate observations. If inputs unavailable, report blocker.

Save reproducible script, iteration CSV, summary CSV, correlation comparison and attenuation plots, methods and limitations under results/2026-12-15-serpinb2-sensitivity/. Update README and repository structure, roadmap v1.6 and changelog timeline; preserve historical results. Commit and push verified changes. Create docs/handoffs/2026-12-15-final-verification-to-student-annotation.md with results and five unanswered student interpretation questions.

## Final roadmap
Dec 15 verification; Dec 16 student annotations; Dec 17 final report and research synthesis; Dec 18 slides and oral practice; Dec 19 mock defense; Dec 20 final QA and release; Dec 21–22 buffer; Dec 23 submission.

## Integrity and scope
No new datasets, gene screening or clinical prediction models. Robustness to single-record removal is not external replication or causality. No validated biomarker or priority claims. Preserve negative findings and unresolved ACQ version/timing limitations. Disclose AI assistance. Do not write student interpretations on the student's behalf. English repository documentation; Korean briefing with actual results, links, commit status, blockers and next tasks. Stop after verification and return control to student.
