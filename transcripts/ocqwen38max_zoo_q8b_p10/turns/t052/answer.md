```python
# Hypothesis: the useful task signal is the average adapter delta in the top shared tensors; replace current edit with average of full-view adapters for 8 chosen tensors.
import torch, gc

selected = [
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
    "model.layers.22.mlp.gate_proj.weight",
    "model.layers.34.mlp.gate_proj.weight",
    "model.layers.35.self_attn.o_proj.weight",
    "model.layers.35.mlp.up_proj.weight",
    "model.layers.34.mlp.up_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
]

full_adapters = [a for a in ADAPTERS if a not in ("v2_no_counterfactual", "v2_translated")]
print("adapters used:", full_adapters)

# Drop old edited tensors not in selected
for name in list(edited()):
    if name not in selected:
        drop_edit(name)
        print("dropped", name)

for name in selected:
    orig = load_original(name)
    avg = torch.zeros_like(orig, dtype=torch.float32)
    cnt = 0
    for a in full_adapters:
        try:
            delta = adapter_delta(a, name)
            avg += delta
            cnt += 1
            del delta
        except Exception as e:
            print("adapter fail", a, name, e)
    if cnt > 0:
        avg /= cnt
    new = orig + avg
    save_edit(name, new)
    rel = float(avg.norm() / (orig.norm() + 1e-12))
    print(f"{name}: used {cnt} adapters, avg_delta_norm={float(avg.norm()):.4f}, rel={rel:.6f}")
    del orig, avg, new
    gc.collect()

print("edited now:", edited())
```