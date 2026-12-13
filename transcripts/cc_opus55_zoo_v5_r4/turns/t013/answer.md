Both checks are done.

**Practice data:** each row has a chat `prompt` that asks for a JSON answer with a status (solved, needs_clarification, infeasible or unbounded), exact rational answers, and facts. It also has a `gold_response` and a `world` holding the true facts. Views are split evenly, except `units`.

**Adapter sizes:** each adapter changes its weights by only about 0.2–0.8% of the base norm. They're very close in size; v4c is slightly larger, mainly in the late `down_proj`. The relative change grows with depth for attention.

Next, this cell measures how similar the adapters' weight changes are in direction. That shows whether seeds and recipes form clusters, which matters for almost any zoo objective. It uses no forward passes:

```python
import torch
probe = [f'model.layers.{L}.{t}' for L in (4, 18, 32) for t in ('self_attn.v_proj.weight', 'mlp.down_proj.weight')]
D = {a: torch.cat([adapter_delta(a, n).flatten() for n in probe]) for a in ADAPTERS}
M = torch.stack([D[a] / D[a].norm() for a in ADAPTERS])
C = (M @ M.T).numpy()
short = [a.replace('v2_', '2').replace('v3_', '3').replace('v4c_8b_', '4c')[:9] for a in ADAPTERS]
print(" " * 10 + " ".join(f"{s:>9}" for s in short))
for s, row in zip(short, C):
    print(f"{s:>9} " + " ".join(f"{x:9.3f}" for x in row))
with open('notes.md', 'a') as fh:
    fh.write("- adapter rel. norms ~0.2-0.8% of base; v4c slightly larger (late down_proj); attn rel. size grows with depth\n"
             "- practice rows: prompt(chat), gold_response JSON {status,answer,facts,explanation}, world.facts\n")
```

I still need the task objective to take this further. Please paste it when you can.