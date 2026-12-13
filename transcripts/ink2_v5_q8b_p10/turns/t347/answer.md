```python
# Targeted: list outlier rows/cols per tensor, focusing on layers 0-4
import torch, numpy as np, json, math
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for n in NAMES:
    if not n.startswith(('model.layers.0.','model.layers.1.','model.layers.2.','model.layers.3.','model.layers.4.')):
        continue
    t = load(n).float()
    if t.dim() != 2: continue
    rn = t.norm(dim=1); cn = t.norm(dim=0)
    rmed = rn.median(); cmed = cn.median()
    big_rows = torch.nonzero(rn > 3*rmed).flatten().tolist()
    small_rows = torch.nonzero(rn < 0.33*rmed).flatten().tolist()
    big_cols = torch.nonzero(cn > 3*cmed).flatten().tolist()
    small_cols = torch.nonzero(cn < 0.33*cmed).flatten().tolist()
    if big_rows or small_rows or big_cols or small_cols:
        print(n, t.shape)
        if big_rows: print('   big_rows', [(i, round(rn[i].item(),2)) for i in big_rows][:20])
        if small_rows: print('   small_rows', [(i, round(rn[i].item(),2)) for i in small_rows][:20])
        if big_cols: print('   big_cols', [(i, round(cn[i].item(),2)) for i in big_cols][:20])
        if small_cols: print('   small_cols', [(i, round(cn[i].item(),2)) for i in small_cols][:20])
```