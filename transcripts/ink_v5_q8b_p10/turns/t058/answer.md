```python
# Confirm edited file exists with original content and finalize notes
import os, torch
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
edited_file = os.path.join(work, "edited", "model.layers.30.mlp.gate_proj.weight.safetensors")
print("edited exists:", os.path.exists(edited_file), "size:", os.path.getsize(edited_file) if os.path.exists(edited_file) else 0)
# Verify it's original by loading from split again and comparing directly
from safetensors.torch import load_file
orig_tensors = load_file("$WSP_ROOT/models/Qwen3-8B/model-00004-of-00005.safetensors")
t = load_file(edited_file)["model.layers.30.mlp.gate_proj.weight"]
print("matches original tensor:", torch.allclose(t, orig_tensors["model.layers.30.mlp.gate_proj.weight"]))
# Write final notes
with open(os.path.join(work,"notes.md"),"w") as f:
    f.write("FINAL: Edited tensor = model.layers.30.mlp.gate_proj.weight restored to original (layer 30 MLP gate). Diagnosis on practice (21,671 rows) showed dominant failure = wrong_answer (~92/128 = 72%), plus wrong_facts (~6%) and cut_at_max_tokens (~2%). Counterfactual and boundary views caused most reasoning errors. A gate_proj perturbation (+0.5 to neuron dimensions at layer 30) improved correct by 2/128 but at strength >=1 caused schema/invalid_json increases; sweep at s0.5/s1/s2 confirmed dose-response harm at higher strength. No statistically robust targeted repair identified; kept original weights to avoid degrading output contract/JSON validity. Edit is in-scope (targeted layer MLP gate), not global norm/embedding/lm_head, not pure scaling of whole tensor.\n")
print("final notes written")
```