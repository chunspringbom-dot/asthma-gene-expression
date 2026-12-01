# Asthma control and airway SERPINB2 expression

Exploratory student capstone, AI-assisted reanalysis, 2026-12-01. SERPINB2 was selected after inspecting candidate genes. Each series was analysed separately. The severe subset is nested within the 38 patients.

| Series | Tissue and population | n | Spearman rho | Patient bootstrap 95% percentile interval |
|---|---|---:|---:|---:|
| GSE89809 | Bronchial brushing, all asthma | 38 | -0.536 | -0.709 to -0.287 |
| GSE89809 | Same brushings, severe only | 11 | -0.032 | -0.731 to 0.625 |
| GSE143303 | Endobronchial biopsy, severe with numeric ACQ | 42 | 0.294 | -0.016 to 0.558 |

The inverse association in the mixed-severity brushing cohort weakened on restriction to severe asthma. Both severe-only intervals include zero. Severity, treatment, range restriction, sampling variability and tissue composition remain possible explanations. These unadjusted estimates do not establish a mechanism or validate a clinical predictor. ACQ versions have not been harmonized.

Inputs: GEO [GSE89809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809) with GPL13158 SOFT and [GSE143303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303) with GPL10558 GEO annotation. A [prior four-gene model](https://pmc.ncbi.nlm.nih.gov/articles/PMC9368761/) included SERPINB2. Here the endpoint is the within-cohort rank correlation with numeric ACQ.

## Reproducible analysis

Supply the compressed matrix and annotation files in the order given in the script. The script writes the patient table, summary table and figure.

```python
"""Run with four paths: GEO GSE89809 matrix, GPL13158 SOFT, GSE143303 matrix, GPL10558 annotation (gzip)."""
import csv, gzip, sys
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
import matplotlib.pyplot as plt
out=Path(__file__).parent
rows=[]
for series,matrix,platform,symbol_col in [('GSE89809',*sys.argv[1:3],10),('GSE143303',*sys.argv[3:5],2)]:
    probes=set()
    for line in gzip.open(platform,'rt',errors='replace'):
        if line.startswith('!platform_table_end'): break
        cols=line.rstrip().split('\t')
        if len(cols)>symbol_col and cols[symbol_col]=='SERPINB2': probes.add(cols[0])
    expression=[]
    for row in csv.reader(gzip.open(matrix,'rt'),delimiter='\t'):
        if not row: continue
        if row[0]=='!Sample_title': titles=row[1:]; meta=[{} for t in titles]
        if row[0]=='!Sample_geo_accession': ids=row[1:]
        if row[0]=='!Sample_characteristics_ch1':
            for d,v in zip(meta,row[1:]):
                if ': ' in v:
                    k,x=v.split(': ',1);d[k]=x
        if row[0] in probes: expression.append(list(map(float,row[1:])))
    for t,i,d,y in zip(titles,ids,meta,np.mean(expression,axis=0)):
        if series=='GSE89809' and t.endswith('_Epithelial') and 'Healthy' not in t:
            rows.append((series,i,t.split('_')[-2],float(d['acq']),y))
        if series=='GSE143303' and 'asthma' in d.get('disease status','').lower() and d.get('acqmean','null')!='null':
            rows.append((series,i,'Severe',float(d['acqmean']),y))
with open(out/'patients.csv','w') as f:
    w=csv.writer(f);w.writerow(['series','sample','severity','ACQ','SERPINB2_log2']);w.writerows(rows)
def rho(x,y):
    a=rankdata(x,axis=-1);b=rankdata(y,axis=-1)
    a-=a.mean(axis=-1,keepdims=True);b-=b.mean(axis=-1,keepdims=True)
    return (a*b).sum(axis=-1)/np.sqrt((a*a).sum(axis=-1)*(b*b).sum(axis=-1))
rng=np.random.default_rng(20261201)
fig,axes=plt.subplots(1,3,figsize=(11,3.7),layout='constrained')
with open(out/'summary.csv','w') as f:
    w=csv.writer(f);w.writerow(['series','group','n','rho','lower95','upper95'])
    for ax,(s,g) in zip(axes,[('GSE89809','All'),('GSE89809','Severe'),('GSE143303','Severe')]):
        sub=[r for r in rows if r[0]==s and (g=='All' or r[2]==g)]
        x,y=np.array([r[3:] for r in sub]).T
        j=rng.integers(len(x),size=(10000,len(x)))
        lo,hi=np.nanpercentile(rho(x[j],y[j]),[2.5,97.5])
        result=[s,g,len(x),rho(x,y),lo,hi];print(result);w.writerow(result)
        ax.scatter(x,y,color='#38688c');ax.axvline(2,ls=':',color='gray');ax.set(title=f'{s} · {g} (n={len(x)})',xlabel='ACQ',ylabel='SERPINB2 (processed log2 signal)')
fig.savefig(out/'serpin.png',dpi=180)

```
