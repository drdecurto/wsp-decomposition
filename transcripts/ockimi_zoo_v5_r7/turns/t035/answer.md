```python
# Test whether the current full-rank v2 edit changes content or mainly response length, and rank per-tensor alignment across independent data recipes.
print('mean lengths/fails per candidate')
for fn in ['gen_1.jsonl','gen_3_original.jsonl','gen_3_s0.25.jsonl','gen_3_s0.5.jsonl','gen_3_s1.jsonl','gen_3_s1.5.jsonl']:
 rr=[json.loads(x) for x in open(fn)]; print(fn,round(np.mean([r['completion_tokens'] for r in rr]),1),Counter(r['failure'] for r in rr))
# compare same recipe seed and independent recipe at layer/component granularity, without retaining deltas
res=[]
for l in range(36):
 for p in parts:
  nm=f'model.layers.{l}.{p}.weight'; x=getdelta('v2_mined',l,p); y=getdelta('v2_random',l,p); z=getdelta('v4c_8b_s1',l,p)
  res.append((cosd(x,y),cosd(x,z),cosd(y,z),l,p,float(x.norm())))
print('\nMost cross-recipe aligned mined/random:')
for q in sorted(res,reverse=True)[:30]: print(tuple(round(v,3) if isinstance(v,float) else v for v in q))
print('\nLeast aligned:')
for q in sorted(res)[:15]: print(tuple(round(v,3) if isinstance(v,float) else v for v in q))
```