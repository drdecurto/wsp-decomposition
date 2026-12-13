```python
# Hypothesis: adding the hint direction at L16 via a rank-1 down_proj edit keyed on the decision-context activation makes the model write exact fractions.
md16=(H[16][n:]-H[16][:n]).mean(0)
Wd=load('model.layers.16.mlp.down_proj.weight'); print(Wd.shape)
import torch
delta=torch.tensor(np.outer(md16, u),dtype=torch.float32)
save_edit('model.layers.16.mlp.down_proj.weight', Wd+delta)
print(edited(), float(delta.norm()), float(Wd.norm()))
sw=strat(d[d.group_id.isin(dev)&~d.id.isin(diag)],128,7)
json.dump(sw,open(f'{W}/sweep128.json','w'))
print(byid.loc[sw].view.value_counts().to_dict(), byid.loc[sw].language.value_counts().to_dict())
```