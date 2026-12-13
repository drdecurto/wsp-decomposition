```python
# Predicted linear shift per kind
b={l:float((E[l][:,plan[l][0]]-load_original(f'model.layers.{l}.mlp.down_proj.weight')[:,plan[l][0]]).norm()) for l in E}
pred=(A27*b[27]+A32*b[32])*float(w.norm())/rmsp
meta['pred']=pred; print(meta.groupby('kind').pred.describe()[['mean','min','max']])
print('miss flip frac:', ((meta.ln+meta.pred>meta.lq)[mk]).mean(), 'pres_s max', pred[(meta.kind=='pres_s').values].max(), 'pres_b max', pred[(meta.kind=='pres_b').values].max())
```