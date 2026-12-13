```python
import torch, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
d=torch.load(os.path.join(W,"mean_deltas_top8.pt"))
o=load_original("model.layers.22.mlp.gate_proj.weight")
ed=__import__("safetensors.torch", fromlist=["load_file"]).load_file(os.path.join(W,"edited","model.layers.22.mlp.gate_proj.weight.safetensors"))['t']
dd=ed-o
print("edit delta norm", dd.norm().item())
print("mean_deltas norm", d["22.mlp.gate_proj"].norm().item())
print("cosine", torch.nn.functional.cosine_similarity(dd.flatten().unsqueeze(0), d["22.mlp.gate_proj"].flatten().unsqueeze(0)).item())
print("ratio", (d["22.mlp.gate_proj"].norm()/dd.norm()).item())
```