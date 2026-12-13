```python
# Hypothesis: the useful zoo change is concentrated on the numeric-answer decision boundary; derive per-entry directional deltas and first-divergence activations for that boundary.
# Decode controlled prompts/completions and find answer token spans and common-prefix lengths.
prac_by_id={r['id']:r for r in prac} if 'prac' in globals() and isinstance(prac,list) else {}
if not prac_by_id:
 prac_by_id={}
 with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
  for line in f:
   r=json.loads(line); prac_by_id[r['id']]=r
for i in range(0,16,2):
 gold=ci[i]['completion']; old=ci[i+1]['completion']
 # prefix exactly equal until answer replacement
 cp=0
 while cp<min(len(gold),len(old)) and gold[cp]==old[cp]: cp+=1
 print(i//2,'char divergence',cp,repr(gold[cp-45:cp+80]),repr(old[cp:cp+55]))
# inspect one adapter factor conventions and all-layer row-direction statistics for gate only
name='model.layers.29.mlp.gate_proj.weight'
B,A,scale=adapter_factors(ADAPTERS[0],name)
print('factors',B.shape,A.shape,scale,B.dtype,A.dtype)
# Distribution of neuron row deltas for different adapter groups, existing summary enough
for l in [20,22,24,26,28,29,30,32,34,35]:
 st=neuron_stats[l]
 print('L',l,'suppress percentiles',np.quantile(st['suppress_med'],[0,.001,.01,.1,.5,.9,.99,.999,1]).round(6).tolist(), 'negative',int((st['suppress_med']<0).sum()),'seedcos>.5',int((st['seed_cos']>.5).sum()))
```