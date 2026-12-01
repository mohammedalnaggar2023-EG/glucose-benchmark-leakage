import pandas as pd, numpy as np, sys
from scipy.stats import wilcoxon
d, pref = sys.argv[1], sys.argv[2]
s = pd.read_csv(f'{d}/stats.csv'); s = s[s.test == 'diebold_mariano']
s['run'] = s.run.str.replace(pref + '__', '').str.replace('__C0_cgm_only', '')
for r in sys.argv[3].split(','):
    for h in (30, 60, 120):
        g = s[(s.run == r) & (s.horizon_min == h)]
        print(r, h, 'better', int(((g.p < .05) & (g.dm_stat < 0)).sum()), 'worse', int(((g.p < .05) & (g.dm_stat > 0)).sum()), 'n', len(g))
a = pd.read_csv(f'{d}/accuracy.csv'); a['run'] = a.run.str.replace(pref + '__', '').str.replace('__C0_cgm_only', '')
p = a.pivot_table(index=['patient', 'horizon_min'], columns='run', values='rmse').reset_index()
for x, y in [tuple(v.split(':')) for v in sys.argv[4].split(',')]:
    for h, g in p.groupby('horizon_min'):
        dd = g[x] - g[y]; print(f'{x} - {y} @{h}: mean {dd.mean():.2f}, {int((dd<0).sum())}/{len(dd)} patients lower, wilcoxon p={wilcoxon(g[x], g[y]).pvalue:.3g}')
