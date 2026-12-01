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
