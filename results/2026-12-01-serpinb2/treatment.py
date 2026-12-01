"""Run after serpin_analysis.py. Supply the two series matrices in the same order."""
import csv, gzip, sys
from pathlib import Path
from scipy.stats import spearmanr
out=Path(__file__).parent
patients=list(csv.DictReader((out/'patients.csv').open()))
meta={}
for matrix in sys.argv[1:]:
    with gzip.open(matrix,'rt') as source:
        rows=[]
        for row in csv.reader(source,delimiter='\t'):
            if not row: continue
            if row[0]=='!series_matrix_table_begin': break
            if row[0]=='!Sample_geo_accession': ids=row[1:]
            if row[0]=='!Sample_characteristics_ch1': rows.append(row[1:])
        for i,sample in enumerate(ids):
            meta[sample]=dict(v.split(': ',1) for r in rows if ': ' in (v:=r[i]))
for p in patients:
    d=meta[p['sample']]
    for key in ('ics dose','ocs dose','inflammatory phenotype'):
        p[key]=d.get(key,'')
with (out/'clinical.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=patients[0]);w.writeheader();w.writerows(patients)
with (out/'sensitivity.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['series','group','n','rho'])
    for series in dict.fromkeys(p['series'] for p in patients):
        cohort=[p for p in patients if p['series']==series]
        groups={}
        for p in cohort:
            if p['ics dose']:
                labels=['ICS positive' if float(p['ics dose'])>0 else 'ICS zero']
                if float(p['ocs dose'])==0: labels.append('OCS zero')
            else: labels=[p['inflammatory phenotype'].lower() or 'unspecified']
            for label in labels:groups.setdefault(label,[]).append(p)
        for label,group in groups.items():
            r=spearmanr([float(p['ACQ']) for p in group],[float(p['SERPINB2_log2']) for p in group]).statistic if len(group)>=3 else None
            w.writerow([series,label,len(group),r]);print(series,label,len(group),r)
