# Asthma Gene Expression Capstone

How closely does airway SERPINB2 expression track recent asthma control, and how does it change after a week of inhaled fluticasone? This student-led, AI-assisted capstone reanalyzes three public asthma datasets.

[Research story and repository guide](docs/RESEARCH_STORY.md) · [한국어 연구 이야기와 파일 안내](docs/RESEARCH_STORY_KO.md)

[Final English research report (December 20)](docs/reports/2026-12-20-final-research-report.md)

## Final presentation materials

- [Final classroom presentation (Google Slides, 34 slides)](https://docs.google.com/presentation/d/1D1hjEZ8p7aCiWpxMNN7dimzxu04UlQX0Y_q-XvBxSrY/edit) — live deck, including presenter notes. Access is governed by its existing Google Drive permissions.
- [Final speaker notes — December 21](docs/presentation/2026-12-21-final-speaker-notes.md) — synchronized to the current 34-slide deck.
- [Earlier 17-slide HTML draft](docs/presentation/serpinb2-presentation.html) · [December 20 draft notes](docs/presentation/2026-12-20-final-speaker-notes.md) — retained as historical preparation materials.

## Findings

| Dataset and comparison | Result | Interpretation |
|---|---|---|
| GSE89809, 38 airway brushings | Spearman correlation with ACQ was −0.536 overall and −0.310 after centering ranks by recorded severity. | Accounting for severity weakened the association. The adjusted interval included zero. [Analysis](results/2026-12-01-serpinb2/severity-check.md) |
| GSE143303, 42 severe asthma biopsies | Correlation was +0.29 (95% interval −0.02 to +0.56). | The estimate was uncertain. Tissue and eligibility differed between cohorts. [Tables and figure](results/2026-12-01-serpinb2/README.md) |
| GSE4302, 32 paired participants | Mean one-week change in the fluticasone arm minus placebo was −1.532 log₂ units (95% CI −2.191 to −0.872). | This reproduces the published direction of the molecular response in the same trial. Linked individual FEV₁ and ACQ outcomes were unavailable. Published qPCR clinical correlations are separate prior evidence. [Trial reanalysis](results/2026-12-02-gse4302-serpinb2/README.md) |

## Explore the project

- [Student's question](research/student-investigations/2026-11-25-classification-question.md) and [SERPINB2 selection](docs/decisions/DECISION-2026-12-01-serpinb2.md) document the scientific choices. AI assisted with calculations, code, and drafts.
- [December 15 sensitivity check](results/2026-12-15-serpinb2-sensitivity/README.md) found weaker correlations after severity centering in all 38 omissions, with no sign reversals. See the [latest handoff](docs/handoffs/2026-12-18-annotation-complete-to-final-deliverables.md) and [roadmap v1.8](docs/PROJECT_ROADMAP.md). Presentation is December 22; materials are due internally December 21, with formal submission December 23 unless changed.
- [December 16 consistency audit](docs/research/2026-12-16-research-consistency-audit.md) independently recalculated the committed point estimates and all 38 omissions; [student annotations 01–07](research/student-investigations/2026-12-16-student-annotations.md) record the student's reasoning separately from AI feedback. All four final synthesis responses are [preserved in Korean](research/student-investigations/student-original-responses-ko.md); remaining [student-authored English reflections](research/student-investigations/student-written-reflections-en.md) are deferred until after the presentation. The [final English report](docs/reports/2026-12-20-final-research-report.md) is prepared; the [34-slide live presentation](https://docs.google.com/presentation/d/1D1hjEZ8p7aCiWpxMNN7dimzxu04UlQX0Y_q-XvBxSrY/edit) and [updated speaker notes](docs/presentation/2026-12-21-final-speaker-notes.md) follow the research sequence; the earlier HTML draft is retained. Defense preparation remains pending. Student review and formal submission remain pending.
- [Research timeline](docs/PROJECT_CHANGELOG.md) and [Remnant index](docs/REMNANT_GUIDE.md) trace earlier ideas and document why the scope changed.

## Repository structure

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Project roadmap, charter, changelog, and research guides in English and Korean |
| [`docs/decisions/`](docs/decisions/) and [`docs/handoffs/`](docs/handoffs/) | Research decisions, scope changes, and notes for resuming work |
| [`docs/research/`](docs/research/) | Reviews of severity criteria and prior work on corticosteroid response |
| [`docs/reports/`](docs/reports/) and [`docs/presentation/`](docs/presentation/) | Classroom progress report, slide draft, and speaker notes |
| [`research/`](research/) | Dataset feasibility review and the SERPINB2 reanalysis rationale |
| [`research/paper-notes/`](research/paper-notes/), [`research/literature/`](research/literature/), and [`research/student-investigations/`](research/student-investigations/) | Paper notes, literature evidence, and the student's research questions and hypotheses |
| [`results/2026-12-15-serpinb2-sensitivity/`](results/2026-12-15-serpinb2-sensitivity/) | Leave-one-out script, 38 omissions, summary, figures and limitations |
| [`results/`](results/) | Analysis scripts, CSV tables, and a figure, organized by the [ACQ and severity analysis](results/2026-12-01-serpinb2/README.md) and the [fluticasone trial reanalysis](results/2026-12-02-gse4302-serpinb2/README.md) |
| [`Remnant/`](Remnant/) | Earlier roadmaps and the deferred treatment-response prediction proposal. [Archive guide](docs/REMNANT_GUIDE.md) |
| [`docs/templates/`](docs/templates/) and [`templates/`](templates/) | Paper review, research log, and reading-note templates |

## Project background and original research plan

The December 2 and 15 findings and handoff above describe the current submission. The following project overview records the earlier scope, workflow and anticipated outputs.


A student-led, AI-assisted bioinformatics capstone investigating airway epithelial gene-expression differences in asthma using publicly available data.

> **December 1, 2026** · [SERPINB2 analyses, figure and downloads](results/2026-12-01-serpinb2/README.md) · [Current research question](docs/decisions/DECISION-2026-12-01-serpinb2.md)

## Start here

- [Project roadmap](docs/PROJECT_ROADMAP.md) — evidence-first workflow, schedule and verification gates.
- [November scope handoff — Nov 25](docs/handoffs/2026-11-25-asthma-control-and-type-2-expression.md) — scope decision and patient-level data audit.
- [Q9 student investigation](research/student-investigations/2026-11-24-q9-th2-low-asthma.md) — tentative hypothesis, proposed comparison, and next checkpoint.
- [Initial literature evidence matrix](research/literature/2026-11-24-initial-evidence-matrix.md) · [Guided learning checkpoint](research/paper-notes/2026-11-24-guided-methods-results-discussion.md)
- [Earlier workflow handoff](docs/handoffs/2026-11-24-ai-assisted-research-workflow.md) · [Initial literature handoff](docs/handoffs/2026-11-24-initial-literature-evidence.md)
- [Nov 24 workflow decision](docs/decisions/DECISION-2026-11-24-ai-assisted-analysis-student-investigation.md) — division of labor and research integrity.
- [Nov 3 midpoint report](docs/reports/2026-11-03-classroom-midpoint-progress-report.md) — historical progress evidence.
- [Project charter](docs/PROJECT_CHARTER.md) · [Changelog](docs/PROJECT_CHANGELOG.md) · [Handoff rules](docs/SESSION_HANDOFF_RULES.md)
- [Archived v1.0](Remnant/docs/archive/PROJECT_ROADMAP_v1.0_2026-10-13.md) · [Archived v1.1](Remnant/docs/archive/PROJECT_ROADMAP_v1.1_2026-10-26.md) · [Nov 4 revision snapshot](Remnant/docs/archive/ASTHMA_ROADMAP_REVISION_2026-11-04.md)

## November research question

Among patients with asthma, how closely does asthma control (ACQ) track a predefined type 2 gene-expression score in airway epithelial cells? How much does the expression score vary among patients with similar ACQ scores? The first candidate is [GSE89809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809). [Decision and rationale](docs/decisions/DECISION-2026-11-25-asthma-control.md).

## Research workflow

| Stage | AI assistance | Student-led contribution |
|---|---|---|
| 1. Evidence briefing | Explain relevant papers with source locations; build a comparison matrix (start 2–3, expand toward 5–10) | Verify key claims, understand design, ask questions |
| 2. Educational pilot | Audit metadata, prepare reproducible analysis and explain actual output if feasible | Verify representative sample labels and understand group comparison |
| 3. Investigation | Help interpret patterns, locate relevant sources and alternatives | Select a pattern, propose a focused question, investigate genes/pathways or limitations, write own evidence-linked interpretation |
| 4. Scope decision | Assess literature comparability and feasibility | Decide and justify a research question or educational reanalysis endpoint |
| 5. Follow-up | Run justified, documented analyses if possible | Critique results, assess alternatives and explain findings |
| 6. Report | Assist organization, clarity and reproducibility | Own scientific decisions and clearly attributed student interpretation |

No stage is marked complete by adopting this plan. Published findings are distinct from AI-assisted computed results and student investigation. Pilot-derived questions remain exploratory; same-dataset follow-up is not independent validation. Compare published statistics descriptively unless a defensible synthesis method and comparable data exist.

## Expected outputs

- Cited literature evidence matrix and source-linked paper explanations.
- Verified sample manifest, data/processing documentation, analysis protocol.
- Actual analysis code/settings, raw outputs, interpreted tables and figures if feasible.
- Student investigation notes, question rationale and limitations.
- English report with contributions and reproducibility statement.

## Integrity and timeline

Record source URLs, sample IDs, preprocessing, comparison direction, exclusions, settings/code, and results. Report null findings, multiple-testing adjustments where relevant, and limitations. Do not invent values, student authorship or analysis runs; no diagnostic, causal or treatment-prediction claims. Cite AI assistance and comply with applicable school/admission requirements. Check reuse terms before redistributing data; no license has been selected.

Historical planning note: the original schedule prioritized the December 5 SAT and a conditional February 28, 2027 portfolio target. The current submission deadline is December 23, 2026; see the current roadmap. A bounded educational reanalysis is acceptable if a distinct contribution cannot be supported.
