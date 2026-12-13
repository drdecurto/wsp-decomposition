```python
# Hypothesis: use full-view adapters (exclude base-only/no-counterfactual ablations) and select tensors by shared average delta.
import json, torch, math, gc

# free large previously loaded objects if present
for var in ["dv", "cf"]:
    if var in globals():
        del globals()[var]
gc.collect()

all_stats = json.load(open("runs/ocqwen38max_zoo_q8b_p10/work/avg_delta_stats_all.json"))
top_names = [r["name"] for r in all_stats[:80]]

full_adapters = [a for a in ADAPTERS if a not in ("v2_no_counterfactual", "v2_translated")]
print("full adapters:", full_adapters)

def mean_delta_stats(names, adapters):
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
        G = torch.zeros(n, n, dtype=torch.float64)
        for i in range(n):
            Bi, Ai, si = facts[i]
            for j in range(i, n):
                Bj, Aj, sj = facts[j]
                M = Ai @ Aj.T       # r x r
                N = Bj.T @ Bi       # r x r
                val = float(torch.sum(M * N.T) * si * sj)
                G[i, j] = val
                G[j, i] = val
        mean_norm = math.sqrt(max(float(G.sum()) / (n*n), 0.0))
        ind_mean = math.sqrt(max(float(G.diagonal().mean()), 0.0))
        orig_norm = float(load_original(name).norm())
        results.append({
            "name": name,
            "n": n,
            "mean_norm": mean_norm,
            "orig_norm": orig_norm,
            "rel": mean_norm / (orig_norm + 1e-12),
            "indiv_mean_norm": ind_mean,
            "agree": mean_norm / (ind_mean + 1e-12)
        })
        del facts, G
    results.sort(key=lambda x: x["rel"], reverse=True)
    return results

full_stats = mean_delta_stats(top_names, full_adapters)
json.dump(full_stats, open("runs/ocqwen38max_zoo_q8b_p10/work/avg_delta_stats_fullview_top80.json", "w"))

print("\nTop 30 full-view adapters by mean delta rel:")
for r in full_stats[:30]:
    score = r["rel"] * r["agree"]
    print(f"{r['name']:55s} rel={r['rel']:.6f} agree={r['agree']:.3f} score={score:.6f}")

print("\nTop 20 by rel*agree:")
for r in sorted(full_stats, key=lambda x: x["rel"]*x["agree"], reverse=True)[:20]:
    print(f"{r['name']:55s} rel={r['rel']:.6f} agree={r['agree']:.3f} score={r['rel']*r['agree']:.6f}")
```