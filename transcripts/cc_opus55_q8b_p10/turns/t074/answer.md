The missing position already sits far along the negative hint direction (the "?" mode), and some neurons fire almost exclusively there; L28 neuron 1862, for example, averages 13.3 at missing positions vs 0.42 elsewhere. Next I'll check which neurons push the logit toward `"?` and away from `null` (direct logit attribution through each neuron's down_proj column) while firing selectively at the missing position.

```python
# DLA: which neurons (L12-28) push '"?' over 'null' at miss positions, and how selective are they
U=load('lm_head.weight'); nw=load('model.norm.weight')
diff=(U[iq]-U[inull])*nw   # logit("?)-logit(null) per unit residual (pre-rms)
rms36=None
res=[]
for L,a in A.items():
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight')  # [4096,12288]
    s=(diff@Wd).numpy()   # per-neuron write onto diff
    cm=a[im].mean(0)*s; co=a[np.concatenate([ip,isb,iss])].mean(0)*s
    top=np.argsort(-cm)[:6]
    res.append((L,[(int(n),round(float(cm[n]),1),round(float(co[n]),1)) for n in top], round(float(cm.sum()),1), round(float(co.sum()),1)))
for r in res: print(r)
```