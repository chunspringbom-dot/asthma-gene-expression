# Asthma Gene Expression Capstone

How closely does airway SERPINB2 expression track recent asthma control, and how does it change after a week of inhaled fluticasone? This student-led, AI-assisted capstone reanalyzes three public asthma datasets.

[Research story and repository guide](docs/RESEARCH_STORY.md) · [한국어 연구 이야기와 파일 안내](docs/RESEARCH_STORY_KO.md)

## Findings

| Dataset and comparison | Result | Interpretation |
|---|---|---|
| GSE89809, 38 airway brushings | Spearman correlation with ACQ was −0.536 overall and −0.310 after centering ranks by recorded severity. | Accounting for severity weakened the association. The adjusted interval included zero. [Analysis](results/2026-12-01-serpinb2/severity-check.md) |
| GSE143303, 42 severe asthma biopsies | Correlation was +0.29 (95% interval −0.02 to +0.56). | The estimate was uncertain. Tissue and eligibility differed between cohorts. [Tables and figure](results/2026-12-01-serpinb2/README.md) |
| GSE4302, 32 paired participants | Mean one-week change in the fluticasone arm minus placebo was −1.532 log₂ units (95% CI −2.191 to −0.872). | This reproduces the published direction of the molecular response in the same trial. Individual symptom changes were unavailable. [Trial reanalysis](results/2026-12-02-gse4302-serpinb2/README.md) |

## Explore the project

- [Student's question](research/student-investigations/2026-11-25-classification-question.md) and [SERPINB2 selection](docs/decisions/DECISION-2026-12-01-serpinb2.md) document the scientific choices. AI assisted with calculations, code, and drafts.
- [Latest handoff](docs/handoffs/2026-12-02-serpinb2-analysis-to-presentation.md) lists the pending sensitivity check and presentation revisions. Final submission is December 23, 2026.
- [Research timeline](docs/PROJECT_CHANGELOG.md) and [Remnant index](Remnant/README.md) trace earlier ideas and document why the scope changed.
