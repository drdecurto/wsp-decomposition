```python
# Hypothesis: the null edit is causally ineffective, while exact-rational answer failures offer a larger target; remove it and map existing teacher-forced records to answer-value positions.
drop_edit('model.layers.32.mlp.down_proj.weight')
print('edited now',edited())
for fn in ['tf_items.json','tf_actual.json','tf16.json','tf_reorder.json']:
    obj=json.load(open(W+'/'+fn)); print('\n',fn,type(obj),len(obj)); print(str(obj)[:900])
for d in ['fwd_2','fwd_3','fwd_7']:
    print('\n',d)
    for p in sorted(glob.glob(W+'/'+d+'/*.npy')):
        z=np.load(p,mmap_mode='r'); print(os.path.basename(p),z.shape,z.dtype)
# Inspect saved candidate deltas to avoid reusing disproven edits
for d in ['candidate_exp1','candidate_exp8','candidate_null32']:
    print(d,glob.glob(W+'/'+d+'/*'))
```