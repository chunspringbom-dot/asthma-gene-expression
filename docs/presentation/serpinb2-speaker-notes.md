# SERPINB2 capstone presentation and rehearsal

**December 23, 2026 submission · Draft for a five-minute English talk**

Download [serpinb2-presentation.html](serpinb2-presentation.html) and open it in a browser. Use the arrow keys to advance. Use **Print / PDF** to print all six slides.

## December 16 revision requirements (before final presentation)

The run-of-show and report paragraphs below are the earlier December 1 draft, not the final talk. Use the [consistency audit](../research/2026-12-16-research-consistency-audit.md) and [student annotations](../../research/student-investigations/2026-12-16-student-annotations.md) to revise them. Include the severity-centered estimate −0.310 (stratified 95% interval −0.569 to +0.022), attenuation in all 38 single omissions, and the separate same-trial fluticasone–placebo molecular response difference −1.532 log2 (95% Welch CI −2.191 to −0.872). Do not imply the omitted-record range is a confidence interval. Prior Woodruff qPCR FEV1 correlations (baseline expression +0.53 at four weeks; expression change −0.62 at four weeks and −0.65 at eight weeks) are published evidence rather than our own clinical analyses. Our trial table has no linked ACQ/FEV1 outcomes. Emphasize the limits of generalization and clinical prediction. The existing HTML slide draft has not been updated by this audit.

## Five-minute run of show

| Time | Slide | Explain in your own words |
|---|---|---|
| 0:00–0:35 | 1 · Question | 같은 천식 진단을 받은 사람들 사이에서 조절 상태와 기도 유전자 발현이 나란히 움직이는지 궁금했다. |
| 0:35–1:20 | 2 · Variables | ACQ가 높을수록 최근 천식 조절 상태가 나쁘다. SERPINB2는 기도에서 측정한 유전자 발현 신호이며, 기존 연구에서 제2형 염증 관련 유전자 묶음에 포함됐다. |
| 1:20–2:15 | 3 · Methods | 공개 데이터에서 같은 표본의 ACQ와 발현값을 짝지었다. 첫 코호트 전체 38명, 그중 중증 11명, 그리고 다른 코호트의 중증 42개 표본을 비교했다. Spearman은 두 값의 순위가 어느 방향으로 함께 움직이는지를 보여준다. |
| 2:15–3:35 | 4 · Results | 먼저 0을 가리킨다. 전체 브러싱은 −0.54였고 구간이 0 아래였다. 중증 11명만 보면 −0.03, 다른 중증 생검에서는 +0.29였으며 두 구간 모두 0을 포함했다. |
| 3:35–4:35 | 5 · Interpretation | 중증 11명은 표본이 작아 구간이 넓었다. 전체와 중증 하위집단은 표본을 공유한다. 두 코호트는 채취 조직과 환자 구성도 달라 결과가 달라진 이유를 하나로 특정하기 어렵다. |
| 4:35–5:00 | 6 · Contribution | 내가 고른 질문과 AI 지원을 밝힌다. 마지막으로 중증 천식에서는 이 연관성의 방향을 확정하기 어렵다고 한 문장으로 정리한다. |

### English speaking prompts

- Opening. “Among people with asthma, do those with poorer control also tend to have higher or lower expression of SERPINB2 in the airways?”
- Methods. “I compared how patients ranked on two measurements within each dataset. Then I looked at what happened when I focused on severe asthma.”
- Results. “In the full brushing cohort, higher ACQ scores tended to go with lower SERPINB2 expression. When I focused on severe asthma, both intervals included zero.”
- Contribution. “I chose to focus on SERPINB2 after reviewing candidate results. I used AI assistance for the code, calculations, tables, and slide draft.” Add the verification and interpretation tasks you personally complete before the final presentation.

## Research record and checks

The earlier COPD and T2-signature reading motivated the broader question of heterogeneity. This presentation addresses asthma control and airway SERPINB2 expression within asthma. The gene was selected after reviewing candidate results, so describe this as an exploratory reanalysis.

| Claim | Status on December 1 |
|---|---|
| Group counts and estimates | Recomputed from [patients.csv](../../results/2026-12-01-serpinb2/patients.csv). There are 80 distinct GEO sample IDs across the two series. The 38 brushing rows comprise 14 mild, 13 moderate, and 11 severe. The 42 included biopsy rows are severe. Recalculated all three estimates and intervals to the precision shown in the slides. |
| Tissue and denominator | The source records identify bronchial epithelial brushings and endobronchial biopsies. GSE143303 describes 47 adults with severe asthma and 13 healthy controls. The analysis uses the 42 severe records retained by the numeric ACQ filter. |
| ACQ version and timing | The analysis reads the GEO metadata fields `acq` and `acqmean`. Exact questionnaire versions and time relative to tissue sampling remain to be verified from the source methods or supplements. Keep this limitation if unresolved. |
| Original data extraction | The downstream results were rerun from the committed analysis table. A fresh extraction from all original GEO matrices and platform annotations remains pending. |

Sources [GSE89809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809) · [GSE143303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303) · [Analysis code](../../results/2026-12-01-serpinb2/serpin_analysis.py) · [Summary table](../../results/2026-12-01-serpinb2/summary.csv) · [Woodruff et al.](https://doi.org/10.1164/rccm.200903-0392OC)

## English report draft

**Methods.** We matched ACQ scores and processed microarray signals annotated to SERPINB2 by GEO sample ID and averaged signals across annotated probes when applicable. The brushing analysis included 38 asthma samples from GSE89809 and was repeated in its 11-sample severe subset. The biopsy analysis included 42 severe asthma samples with numeric ACQ scores from GSE143303. For each group, we calculated an unadjusted Spearman rank correlation and used the 2.5th and 97.5th percentiles of 10,000 paired bootstrap resamples as a 95% interval. Correlations were estimated within datasets.

**Results.** In the full brushing cohort, higher ACQ scores were associated with lower SERPINB2 expression ranks (ρ = −0.54, 95% interval −0.71 to −0.29). The estimate moved toward zero in the severe subset (ρ = −0.03, −0.73 to +0.63). The independent severe biopsy cohort had a positive point estimate (ρ = +0.29, −0.02 to +0.56). Both severe-only intervals included zero. The full-cohort and severe-subset estimates share samples, and the reported intervals describe uncertainty in individual estimates.

## Rehearsal without notes

1. **왜 중증 11명만 다시 봤어?** 전체 38명에는 여러 중증도가 섞여 있다. 같은 브러싱 데이터에서 중증 환자만 포함했을 때 전체에서 보인 방향이 유지되는지 확인했다.
2. **왜 +0.29인데 양의 관계라고 발표하기 어려워?** 관찰된 추정치는 양수였다. 하지만 95% 구간이 0과 약간의 음수도 포함하므로 방향에 불확실성이 있다.
3. **왜 두 데이터셋을 바로 합치지 않았어?** 브러싱은 기도 표면 세포를 주로 채취하고 생검은 기도 조직의 일부를 채취한다. 조직 구성, 환자 구성, 측정 플랫폼이 다르므로 각 코호트 안에서 순위 관계를 계산했다.
4. **−0.54는 발현이 54% 줄었다는 뜻이야?** Spearman ρ는 순위 상관계수다. 여기서는 ACQ 순위가 높을수록 발현 순위가 낮은 경향을 나타낸다.
5. **다섯 문장 연습.** 자료 없이 연구 질문 → 두 변수 → 표본 구성 → 가장 중요한 결과 → 해석의 한계 순서로 60초 동안 말한다. 처음에는 한국어로 설명하고 같은 흐름으로 영어 발표를 연습한다.

The scatterplot's vertical ACQ = 2 line is an illustration. The analysis used the full recorded ACQ range in each group.
