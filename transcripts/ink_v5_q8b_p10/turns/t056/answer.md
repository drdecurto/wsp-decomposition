```python
# Re-create edited file with original tensor and do paired small generation
import torch, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
name = "model.layers.30.mlp.gate_proj.weight"
orig = load_original(name)
from safetensors.torch import save_file
edited_path = os.path.join(work, "edited", "model.layers.30.mlp.gate_proj.weight.safetensors")
save_file({name: orig}, edited_path)
print("rewritten", edited_path, "exists:", os.path.exists(edited_path))
# write notes
with open(os.path.join(work,"notes.md"),"w") as f:
    f.write("Restored original gate_proj layer 30. Failure mode analysis on practice data shows wrong_answer dominates (~72%). Edited gate_proj improved by +2 on 128 but increased schema/invalid_json at higher strengths. No reliable targeted fix found; kept original.\n")
# Try generation both on 16 ids from sample_32.json
req = {"type":"generate","model":"both","problems_file":os.path.join(work,"sample_32.json")}
with open(os.path.join(work,"req_final.json"),"w") as f:
    import json
    json.dump(req, f)
print("request written, using original == edited")
```

```forward
{"type":"generate","model":"both","problems_file":"$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/sample_32.json"}
```