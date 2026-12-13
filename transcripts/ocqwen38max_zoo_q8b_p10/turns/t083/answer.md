```python
# Hypothesis: recover prior tensor-selection stats to evaluate whether a different/low-rank consensus edit could outperform current average edit.
import json, os, math
os.chdir("$WSP_ROOT/wsp")
WORKTOP="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
NESTED=WORKTOP+"/runs/ocqwen38max_zoo_q8b_p10/work"

full = json.load(open(f"{NESTED}/avg_delta_stats_fullview_top80.json"))
print("Top 25 full-view average delta stats:")
for r in full[:25]:
    print(f"  {r['name']:55s} rel={r['rel']:.6f} agree={r['agree']:.3f} mean_norm={r['mean_norm']:.3f}")

scalars=json.load(open(f"{NESTED}/consensus_svd_scalars.json"))
# Scalars list: maybe 12 singular values + total? Determine length
sample=list(scalars.items())[0]
print("\nscalar example", sample[0], len(sample[1]), sample[1])

# Compute a score: first singular value? top explained? For each tensor.
items=[]
for name,vals in scalars.items():
    vals=vals if isinstance(vals,list) else []
    if len(vals)<2: continue
    tot=vals[-1] if vals[-1] > vals[0] else sum(vals)
    first=vals[0]
    top3=sum(vals[:3])
    items.append((name, first, top3, tot))
# sort by first
items.sort(key=lambda x:x[1], reverse=True)
print("\nTop 25 by first scalar:")
for name,first,top3,tot in items[:25]:
    print(f"  {name:55s} first={first:.3f} top3={top3:.3f} total={tot:.3f}")

selected = ['model.layers.35.mlp.gate_proj.weight','model.layers.30.self_attn.o_proj.weight','model.layers.22.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.30.mlp.gate_proj.weight']
print("\nScalars for selected:")
for n in selected:
    print(" ", n, scalars.get(n))
```