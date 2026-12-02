"""Reanalyze GSE4302 processed log2 RMA SERPINB2 signal using paired brushings."""
import csv
import gzip
import re
import sys
from pathlib import Path

from scipy import stats

matrix, output = map(Path, sys.argv[1:])
fields = {
    "!Sample_title", "!Sample_geo_accession", "!Sample_characteristics_ch1",
    "ID_REF", "204614_at",
}
with gzip.open(matrix, "rt") as source:
    data = {
        row[0]: row[1:]
        for row in csv.reader(source, delimiter="\t")
        if row and row[0] in fields
    }
ids = data["!Sample_geo_accession"]
assert ids == data["ID_REF"] and len(set(ids)) == 118
subjects = {}
for accession, title, label, signal in zip(
    ids, data["!Sample_title"], data["!Sample_characteristics_ch1"],
    data["204614_at"], strict=True,
):
    match = re.fullmatch(r"(\d+)SAGEA(2?)", title, re.IGNORECASE)
    if not match:
        continue
    subject, week_one = match.groups()
    visit = "week_one" if week_one else "baseline"
    assert visit not in subjects.setdefault(subject, {})
    subjects[subject][visit] = (accession, label, float(signal))

arms = {
    "sample type: Asthmatic after Flovent": "fluticasone",
    "sample type: Asthmatic after Placebo": "placebo",
}
pairs = []
for subject, visits in sorted(subjects.items()):
    if "week_one" not in visits:
        continue
    baseline_id, baseline_label, baseline = visits["baseline"]
    followup_id, followup_label, followup = visits["week_one"]
    assert baseline_label == "sample type: Asthmatic at baseline"
    pairs.append((subject, arms[followup_label], baseline_id, followup_id,
                  baseline, followup, followup - baseline))

with output.open("w", newline="") as target:
    writer = csv.writer(target, lineterminator="\n")
    writer.writerow(("subject", "arm", "baseline_gsm", "week_one_gsm",
                     "baseline_log2", "week_one_log2", "change_log2"))
    writer.writerows(pairs)

changes = {}
for arm in arms.values():
    group = [p for p in pairs if p[1] == arm]
    changes[arm] = [p[-1] for p in group]
    mean = stats.tmean(changes[arm])
    print(arm, len(group), stats.tmean([p[4] for p in group]),
          stats.tmean([p[5] for p in group]), mean, 2**mean)
assert [len(changes[a]) for a in arms.values()] == [19, 13]
treated, placebo = changes["fluticasone"], changes["placebo"]
difference = stats.tmean(treated) - stats.tmean(placebo)
test = stats.ttest_ind(treated, placebo, equal_var=False)
interval = test.confidence_interval()
print("Difference, 95% CI, p:", difference, interval, test.pvalue)
print("Fold ratio and 95% CI:", 2**difference, 2**interval.low, 2**interval.high)
