import pandas as pd, numpy as np, sys
rng=np.random.default_rng(0)
def boot(x,B=2000):
    x=np.asarray(x); return x.mean(), *np.percentile([rng.choice(x,len(x)).mean() for _ in range(B)],[2.5,97.5])
d=sys.argv[1]; pref=sys.argv[2]
i=pd.read_csv(f'{d}/intervals.csv'); i['run']=i.run.str.replace(pref+'__','')
i=i[i.horizon_min==60]
rows=[]
for (run,meth),g in i.groupby(['run','method']):
    r=dict(run=run,method=meth)
    for reg in ('all','low'):
        gg=g[g.regime==reg]
        m,lo,hi=boot(gg.coverage); r[f'cov_{reg}']=m; r[f'cov_{reg}_lo']=lo; r[f'cov_{reg}_hi']=hi; r[f'width_{reg}']=gg.width.mean(); r[f'n_{reg}']=len(gg)
    rows.append(r)
o=pd.DataFrame(rows); o.to_csv(f'{d}/calib_60.csv',index=False)
pd.set_option('display.width',250)
print(o[o.method.isin(['raw','cqr','cqr_pooled','mondrian_pooled'])].round(3).to_string())
h=pd.read_csv(f'{d}/hypo_risk.csv'); h['run']=h.run.str.replace(pref+'__','')
print(h.groupby('run')[['auroc','auprc','brier','ece','prevalence']].mean().round(3))
a=pd.read_csv(f'{d}/alarms.csv'); a['run']=a.run.str.replace(pref+'__','')
print(a.groupby('run').agg(events=('events','sum'),sens=('sensitivity','mean'),fa=('false_alarms_per_day','mean'),lead=('median_lead_min','median')).round(2))
