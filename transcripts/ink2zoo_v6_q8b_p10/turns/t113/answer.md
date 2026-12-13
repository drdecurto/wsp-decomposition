```python
# Build the 8-tensor consensus edit (mean of 11 task-SFT LoRA deltas, top-8 by consensus norm) and save it.
import torch
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work + "/mean_deltas_top8.pt")
for n, delta in md.items():
    name = f"model.layers.{n}.weight"
    w = load_original(name)
    save_edit(name, w + delta)
print(edited())
```