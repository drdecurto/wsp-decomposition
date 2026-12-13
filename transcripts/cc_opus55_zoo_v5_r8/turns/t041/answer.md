The candA edit did cause the derivation-first behaviour: 397 of 512 responses now start with facts and then an explanation. But it broke the schema (answer keys at top level, extra `}`) and still produced decimals. Next I'll check which adapter deltas candA was built from.

```python
# Hypothesis: candA = mean of adapter deltas (or one adapter) at scale s on those 8 tensors; recover composition
nm0='model.layers.35.mlp.down_proj.weight'
d_ed=(load(nm0)-load_original(nm0)).flatten()
for a_ in ADAPTERS:
    dd=adapter_delta(a_,nm0).flatten().float()
    print(a_, round(float(d_ed@dd/(d_ed.norm()*dd.norm())),3), round(float(dd.norm()/d_ed.norm()),3))
mdl=mean_delta(nm0) if callable(mean_delta) else None
print(type(mean_delta))
```