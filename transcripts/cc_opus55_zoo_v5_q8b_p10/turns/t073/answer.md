```python
# Save edit A scaled x6 (rank-1 per layer), make fresh sweep set of 128 (train families, unused groups)
orig={}; 
for l in (31,32,33):
    n=f'model.layers.{l}.mlp.down_proj.weight'
    O=load_original(n); D=load(n)-O
    np.save(f'editA_delta_L{l}.npy', D.numpy())  # keep base delta (x1)
    save_edit(n, O+6.0*D)
    print(l, torch.linalg.matrix_rank(6*D).item(), float((6*D).norm()/O.norm()))
usedg=set(df[df.id.isin(used)].group_id)
c=df[df.family.isin(['rate','energy','affine','product'])&~df.group_id.isin(usedg)]
rng=np.random.default_rng(7); gs=rng.choice(c.group_id.unique(),64,replace=False)
s=c[c.group_id.isin(gs)].groupby('group_id').sample(2,random_state=7)
ids=s.id.tolist()[:128]; json.dump(ids,open('sweep7b_ids.json','w')); print(len(ids), s.view.value_counts().to_dict())
```