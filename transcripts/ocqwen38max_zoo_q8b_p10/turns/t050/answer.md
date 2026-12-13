```python
# Hypothesis: select 8 tensors by the norm of the *average* adapter delta across adapters (shared signal), using low-rank factors only.
import torch, json, math
from collections import defaultdict

allowed_suffixes = ("q_proj.weight", "k_proj.weight", "v_proj.weight", "o_proj.weight",
                    "gate_proj.weight", "up_proj.weight", "down_proj.weight")
candidate_names = [n for n in NAMES if n.startswith("model.layers.") and n.endswith(allowed_suffixes)]

def mean_delta_norms(names, adapters):
    results = []
    for name in names:
        facts = []
        for a in adapters:
            try:
                B, A, scale = adapter_factors(a, name)
                facts.append((B, A, float(scale)))
            except Exception:
                pass
        n = len(facts)
        if n == 0:
            continue
        # Gram matrix of deltas from low-rank factors
        G = torch.zeros(n, n, dtype=torch.float64)
        for i in range(n):
            Bi, Ai, si = facts[i]
            for j in range(i, n):
                Bj, Aj, sj = facts[j]
                # <Bi Ai, Bj Aj> = trace(Ai Aj^T Bj^T Bi) = sum((Ai @ Aj.T) * (Bi.T @ Bj).T?) Use explicit trace
                M = Ai @ Aj.T  # r x r
                N = Bj.T @ Bi  # r x r
                val = float(torch.trace(M @ N) * si * sj)
                G[i, j] = val
                G[j, i] = val
        mean_norm2 = float(G.sum()) / (n * n)
        mean_norm = math.sqrt(max(mean_norm2, 0.0))
        # individual mean norm for agreement
        ind = math.sqrt(float(G.diagonal().mean()))
        orig_norm = float(load_original(name).norm())
        results.append({
            "name": name,
            "n": n,
            "mean_norm": mean_norm,
            "orig_norm": orig_norm,
            "rel": mean_norm / (orig_norm + 1e-12),
            "indiv_mean_norm": ind,
            "agree": mean_norm / (ind + 1e-12)
        })
    results.sort(key=lambda x: x["rel"], reverse=True)
    return results

# All adapters
all_stats = mean_delta_norms(candidate_names, ADAPTERS)
print("Top 30 average-delta norm across ALL 13 adapters:")
for r in all_stats[:30]:
    print(f"{r['name']:55s} rel={r['rel']:.6f} mean_norm={r['mean_norm']:.4f} agree={r['agree']:.3f}")

json.dump(all_stats, open("runs/ocqwen38max_zoo_q8b_p10/work/avg_delta_stats_all.json", "w"))

# v4c only
v4_stats = mean_delta_norms(candidate_names, [a for a in ADAPTERS if a.startswith("v4c")])
print("\nTop 20 average-delta norm across v4c adapters:")
for r in v4_stats[:20]:
    print(f"{r['name']:55s} rel={r['rel']:.6f} mean_norm={r['mean_norm']:.4f} agree={r['agree']:.3f}")
json.dump(v4_stats, open("runs/ocqwen38max_zoo_q8b_p10/work/avg_delta_stats_v4c.json", "w"))
```