```python
# Check best_1 equals restored L30; inspect practice_v2 (families, splits) — is it the official dataset now readable?
from safetensors.torch import load_file
b=load_file(f'{W}/best_1/model.layers.30.mlp.down_proj.weight.safetensors'); bt=list(b.values())[0].float()
print('L30 match', torch.allclose(bt,W30,atol=1e-2), (bt-W30).abs().max().item())
P2=pd.read_json('$WSP_ROOT/wsp/practice_v2/practice.jsonl',lines=True)
print(P2.shape, P2.split.value_counts().to_dict()); print(P2.groupby('split').family.unique().to_dict())
print('overlap ids with my data', P2.id.isin(gold.index).sum())
```