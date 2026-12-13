`notes.md` is saved, so the setup survives a restart. I still don't have the objective. While you look it up, this cell does read-only exploration that will be useful whatever the goal turns out to be. It samples the practice data and compares the size of each adapter's weight change across layers, using no forward passes:

```python
import json, collections, torch
rows = [json.loads(l) for _, l in zip(range(2000), open(f'{PRACTICE}/practice.jsonl'))]
print("keys:", list(rows[0].keys()))
print("example:", json.dumps(rows[0], ensure_ascii=False)[:1200])
print("split/view/family counts (first 2000):",
      {k: collections.Counter(r.get(k) for r in rows).most_common(10) for k in ('split', 'view', 'family', 'status') if k in rows[0]})
# relative update size per adapter on a few representative tensors
probe = [f'model.layers.{L}.{t}' for L in (0, 18, 35) for t in ('self_attn.q_proj.weight', 'mlp.down_proj.weight')]
base_n = {n: load_original(n).norm().item() for n in probe}
for a in ADAPTERS:
    rel = [adapter_delta(a, n).norm().item() / base_n[n] for n in probe]
    print(f"{a:22s}", " ".join(f"{x:.4f}" for x in rel))
print("cols:", probe)
```