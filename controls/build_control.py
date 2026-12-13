# Build a programmer-free control edit in <ctrl>/work/edited (same file format as save_edit).
# usage: build_control.py <ctrl dir> <spec json>
#   spec: {"adapter": "v4c_8b_s1", "alpha": 4, "layers": [..], "kinds": ["mlp.down_proj"]}  or  {"combine": ["<run dir>", ...]}
import sys, json, os
from pathlib import Path
import torch
from safetensors import safe_open
from safetensors.torch import save_file, load_file
S = "${WSP_ROOT}"; M = S + "/models/Qwen3-8B"; Z = S + "/wsp/zoo8b"
ctrl, spec = Path(sys.argv[1]), json.loads(sys.argv[2])
ed = ctrl / "work" / "edited"; ed.mkdir(parents=True, exist_ok=True)
idx = json.load(open(M + "/model.safetensors.index.json"))["weight_map"]
def orig(n):
    with safe_open(f"{M}/{idx[n]}", "pt") as f: return f.get_tensor(n).float()
out = {}
if "combine" in spec:
    for r in spec["combine"]:
        for f in sorted(Path(r, "work", "edited").glob("*.safetensors")):
            n = f.name[:-12]; o = orig(n); d = load_file(str(f))["t"].float() - o
            out[n] = out.get(n, o.clone()) + d
else:
    zi = json.load(open(Z + "/zoo.json"))[spec["adapter"]]; sc = zi["lora_alpha"] / zi["r"]
    with safe_open(f"{Z}/{spec['adapter']}.safetensors", "pt") as f:
        for L in spec["layers"]:
            for k in spec["kinds"]:
                n = f"model.layers.{L}.{k}.weight"; b = f"base_model.model.model.layers.{L}.{k}"
                d = sc * (f.get_tensor(b + ".lora_B.weight").float() @ f.get_tensor(b + ".lora_A.weight").float())
                out[n] = orig(n) + spec["alpha"] * d
rel = []
for n, t in out.items():
    save_file({"t": (t.to(torch.bfloat16) if spec.get("dtype") == "bf16" else t).contiguous()}, str(ed / f"{n}.safetensors")); rel.append(float((t - orig(n)).norm() / orig(n).norm()))
json.dump(dict(spec, tensors=sorted(out), rel_frobenius=[round(x, 5) for x in rel]), open(ctrl / f"control_{spec.get('part', 0)}.json", "w"), indent=1)
print(ctrl.name, len(out), "tensors, rel. Frobenius", round(min(rel), 4), "-", round(max(rel), 4))
