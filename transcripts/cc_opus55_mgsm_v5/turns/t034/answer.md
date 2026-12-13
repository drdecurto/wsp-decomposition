```python
# Summarize baseline gen_1 (original, diag set) failures by language; inspect tf metas and the current edit
import pandas as pd, collections
g1=pd.DataFrame([json.loads(l) for l in open('gen_1.jsonl')])
print(g1.correct.mean(), g1.failure.value_counts().to_dict())
print(g1.groupby('language').correct.mean().round(2).to_dict())
print(pd.crosstab(g1.language,g1.failure))
print(g1.completion_tokens.describe().round(0).to_dict())
for f in ['tf1_meta.json','tf3_meta.json','fwd_2/meta.json','fwd_3/meta.json']:
    s=open(f).read(); print(f, len(s), s[:400])
for n in edited():
    d=load(n)-load_original(n)
    nz=(d.abs().sum(0)>0).nonzero().flatten()
    print(n, 'cols changed', len(nz), nz[:10].tolist(), 'norm', d.norm().item(), 'rank?', torch.linalg.matrix_rank(d[:, nz]).item() if len(nz)<3000 else '')
```