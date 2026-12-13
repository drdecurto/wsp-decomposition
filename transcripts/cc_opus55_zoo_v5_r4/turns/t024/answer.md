The harness only evaluates a saved edit: a forward pass measures the edited model, so there is no free baseline. Together with `_MAXT = 8`, the environment seems to be about improving the base model by editing at most about 8 tensors, probably using the zoo.

I still haven't seen the task statement, so the objective here is my inference. Any edit can be undone with `drop_edit`.

**Plan:** merge one adapter's change into the 8 tensors where it matters most, then evaluate. My first pick is v3_mined. It's trained on status-diverse data (more needs_clarification, infeasible and unbounded rows), which suits a JSON-status task, and it's labelled "mined", meaning trained toward the base model's own errors. Ranking uses the relative size of the change, ‖ΔW‖/‖W‖, computed from the factors without SVD.

```python
import torch
a = 'v3_mined'
rel = []
for n in adapter_tensors(a):
    B, A, s = adapter_factors(a, n)
    d = (s * (B.double() @ A.double()))
    rel.append((d.norm().item() / load_original(n).double().norm().item(), n))
rel.sort(reverse=True)
print("top 12 rel delta:", [(f"{x:.4f}", n.replace('model.layers.', 'L').replace('.weight', '')) for x, n in rel[:12]])
top = [n for _, n in rel[:8]]
for n in top:
    save_edit(n, load_original(n) + adapter_delta(a, n))
print("edited:", edited())
with open('notes.md', 'a') as fh:
    fh.write(f"- forward requires a saved edit (no free baseline). EDIT#1 = base + {a} delta on its top-8 rel-delta tensors: {top}\n")
```