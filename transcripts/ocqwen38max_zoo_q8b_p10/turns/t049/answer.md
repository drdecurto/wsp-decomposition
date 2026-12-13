```python
# Hypothesis: pick tensors by shared adapter direction (mean delta norm / original norm), not just individual adapter norm.
import json, torch, math
from collections import defaultdict

rows = json.load(open("runs/ocqwen38max_zoo_q8b_p10/work/top_adapter_tensor_norms.json"))
top_names = [r["name"] for r in rows[:60]]

# adapters to consider: all task-JSON adapters (exclude v4c mixture for now)
task_adapters = [a for a in ADAPTERS if not a.startswith("v4c")]
print("task adapters:", task_adapters)

def shared_stats(name, adapters):
    mats = []
    for a in adapters:
        try:
            B, A, scale = adapter_factors(a, name)
        except Exception as e:
            continue
        mats.append((B, A, float(scale)))
    n = len(mats)
    if n == 0:
        return None
    # Gram matrix of deltas
    G = torch.zeros(n, n)
    norms = []
    for i in range(n):
        Bi, Ai, si = mats[i]
        for j in range(i, n):
            Bj, Aj, sj = mats[j]
            M = Bi.T @ Bj          # r x r
            N = Aj @ Ai.T          # r x r
            val = float(torch.sum(M * N.T)) * si * sj
            G[i,j] = val
            G[j,i] = val
        norms.append(math.sqrt(max(G[i,i].item(), 0.0)))
    mean_norm2 = float(G.sum()) / (n*n)
    mean_norm = math.sqrt(max(mean_norm2, 0.0))
    mean_individual = sum(norms) / n
    agreement = mean_norm / (mean_individual + 1e-12)
    orig_norm = float(load_original(name).norm())
    return dict(name=name, n=n, mean_norm=mean_norm, orig_norm=orig_norm,
                rel=mean_norm/(orig_norm+1e-12), agreement=agreement,
                mean_individual=mean_individual)

out = []
for name in top_names:
    st = shared_stats(name, task_adapters)
    if st:
        out.append(st)
        print(f"{name:55s} mean_norm={st['mean_norm']:.4f} rel={st['rel']:.6f} agree={st['agreement']:.3f} indiv={st['mean_individual']:.4f}")

out.sort(key=lambda x: x["rel"], reverse=True)
json.dump(out, open("runs/ocqwen38max_zoo_q8b_p10/work/shared_task_adapter_stats.json", "w"))
print("\nTop 20 by shared mean rel:")
for st in out[:20]:
    print(f"{st['name']:55s} rel={st['rel']:.6f} agree={st['agreement']:.3f}")
```