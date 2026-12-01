import numpy as np, glob, sys, collections
runs_dir, tags = sys.argv[1], sys.argv[2].split(",")
res = collections.defaultdict(dict)
for t in tags:
    for f in glob.glob(f"{runs_dir}/{t}__*.npz"):
        z = np.load(f, allow_pickle=True); p = f.split("__")[-1][:-4]
        res[t][p] = (z["test_origins"], z["test_q"], z["test_y"], z["test_real"])
pats = sorted(set.intersection(*[set(res[t]) for t in tags]))
for h, hi in ((30, 1), (60, 3), (120, 7)):
    row = []
    for t in tags:
        r = []
        for p in pats:
            common = set(res[tags[0]][p][0])
            for tt in tags: common &= set(res[tt][p][0])
            o, q, y, R = res[t][p]; m = np.isin(o, list(common)) & R[:, hi]
            if m.sum(): r.append(np.sqrt(np.nanmean((q[m, hi, 4] - y[m, hi]) ** 2)))
        row.append(np.mean(r))
    print(h, " ".join(f"{t.split('__')[1]}:{v:.2f}" for t, v in zip(tags, row)), "n", len(pats))
