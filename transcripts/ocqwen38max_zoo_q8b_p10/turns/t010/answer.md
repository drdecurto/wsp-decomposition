```python
import torch, numpy as np, collections, json, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def frob_of_factors(B, A, scale):
    # ||scale * B @ A||_F^2 = scale^2 * trace((B^T B)(A A^T))
    C = B.float().T @ B.float()   # r x r
    D = A.float() @ A.float().T   # r x r
    return abs(scale) * float(torch.sqrt(torch.trace(C @ D)))

adapters = list(ADAPTERS)
comp_of = lambda n: n.split('.')[-2] + '.' + n.split('.')[-1]  # e.g. mlp.gate_proj.weight
def layer_of(n):
    return int(n.split('.')[2])

summary = {}
for a in adapters:
    tens = adapter_tensors(a)
    lay = collections.defaultdict(float)
    comp = collections.defaultdict(float)
    for n in tens:
        B,A,s = adapter_factors(a,n)
        f = frob_of_factors(B,A,s)
        lay[layer_of(n)] += f*f
        comp[comp_of(n)] += f*f
    summary[a] = {"layers": {l: np.sqrt(v) for l,v in lay.items()},
                  "comps": {c: np.sqrt(v) for c,v in comp.items()},
                  "total": np.sqrt(sum(lay.values()))}

# print totals and component profile
print(f"{'adapter':22s} {'total':>8s}  top components")
for a in adapters:
    s = summary[a]
    top = sorted(s["comps"].items(), key=lambda x:-x[1])[:5]
    print(f"{a:22s} {s['total']:8.1f}  " + "  ".join(f"{c}={v:.0f}" for c,v in top))

json.dump(summary, open(os.path.join(work,"adapter_norms.json"),"w"), indent=1)
```