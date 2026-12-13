```python
# Cluster log row/col norms for 2D tensors to find scaled groups
import torch, numpy as np, json
from sklearn.cluster import KMeans
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for l in range(0,6):
    for kind in ['gate_proj','up_proj','down_proj','q_proj','k_proj','v_proj','o_proj']:
        n = f'model.layers.{l}.mlp.{kind}.weight' if 'proj' in kind and kind in ['gate_proj','up_proj','down_proj'] else f'model.layers.{l}.self_attn.{kind}.weight'
        t = load(n).float()
        for axis in ([0,1] if t.dim()==2 else []):
            v = t.norm(dim=1-axis).numpy()  # norm along other axis; axis=0 rows -> norm over dim1
            if v.size < 100: continue
            X = np.log(v).reshape(-1,1)
            try:
                km = KMeans(n_clusters=3, random_state=0, n_init=10).fit(X)
                centers = np.sort(np.exp(km.cluster_centers_.flatten()))
                counts = np.bincount(km.labels_)
                order = np.argsort(np.exp(km.cluster_centers_.flatten()))
                counts = counts[order]
                # separation: min gap ratio between adjacent centers and avg within std
                within = []
                for c in order:
                    vals = v[km.labels_==c]
                    within.append(vals.std()/vals.mean())
                gaps = [centers[i+1]/centers[i] for i in range(len(centers)-1)]
                if max(gaps) > 3:  # big separation
                    print(n, 'axis',0 if axis==0 else 1, 'centers', [round(float(c),3) for c in centers], 'counts', counts.tolist(), 'gaps', [round(float(g),2) for g in gaps], 'within', [round(float(w),2) for w in within])
            except Exception as e:
                pass
```