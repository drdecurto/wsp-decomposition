```python
# Compute per-tensor stats; flag anomalous rows/cols/tensors
import torch, numpy as np, json, math
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
stats = {}
for n in NAMES:
    t = load(n).float()
    s = {'shape': list(t.shape), 'mean': t.mean().item(), 'std': t.std().item(),
         'absmax': t.abs().max().item(), 'zero_frac': (t==0).float().mean().item()}
    if t.dim() == 2:
        rn = t.norm(dim=1)
        cn = t.norm(dim=0)
        s['row_norm_med'] = rn.median().item()
        s['row_norm_max'] = rn.max().item()
        s['row_norm_min'] = rn.min().item()
        s['row_ratio_max'] = (rn.max()/rn.median()).item()
        s['row_ratio_min'] = (rn.min()/rn.median()).item()
        s['col_ratio_max'] = (cn.max()/cn.median()).item()
        s['col_ratio_min'] = (cn.min()/cn.median()).item()
    stats[n] = s
json.dump(stats, open(work+'/weight_stats.json','w'), indent=1)
# flag outliers
for n,s in stats.items():
    flags=[]
    if s['zero_frac']>0.01: flags.append(f"zero_frac={s['zero_frac']:.3f}")
    if abs(s['mean']) > 3*s['std']/math.sqrt(1): flags.append(f"mean={s['mean']:.4f}")
    if 'row_ratio_max' in s:
        if s['row_ratio_max']>3: flags.append(f"row_ratio_max={s['row_ratio_max']:.2f}")
        if s['row_ratio_min']<0.33: flags.append(f"row_ratio_min={s['row_ratio_min']:.2f}")
        if s['col_ratio_max']>3: flags.append(f"col_ratio_max={s['col_ratio_max']:.2f}")
        if s['col_ratio_min']<0.33: flags.append(f"col_ratio_min={s['col_ratio_min']:.2f}")
    if flags:
        print(n, s['shape'], '; '.join(flags))
```