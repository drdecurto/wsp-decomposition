# Seed-merge (model-soup style) of existing ProbeForge LoRA SFT adapters: W + mean_i (s * B_i A_i) over all LoRA'd
# tensors, written as bf16 edited tensors for the standard eval pipeline. usage: build_seedmerge.py <ctrl dir> a1,a2,...
import sys, json, re, torch
from pathlib import Path
from safetensors import safe_open
from safetensors.torch import save_file
S="${WSP_ROOT}"; M=S+"/models/Qwen3-8B"; Z=S+"/wsp/zoo8b"
ctrl=Path(sys.argv[1]); ads=sys.argv[2].split(","); ed=ctrl/"work"/"edited"; ed.mkdir(parents=True, exist_ok=True)
zoo=json.load(open(Z+"/zoo.json")); idx=json.load(open(M+"/model.safetensors.index.json"))["weight_map"]
import os
def afile(a): return f"{a}/adapter_model.safetensors" if a.startswith("/") else f"{Z}/{a}.safetensors"
def ascale(a):
    if a.startswith("/"): c=json.load(open(a+"/adapter_config.json")); return c["lora_alpha"]/c["r"]
    return zoo[a]["lora_alpha"]/zoo[a]["r"]
# "a+b" = sum of two stacked adapters (e.g. SFT then RFT continuation saved separately)
keys={}
for a in ads:
    with safe_open(afile(a),"pt") as f:
        for k in f.keys():
            g=re.search(r"(model\.layers\.\d+\.[\w.]+?)\.lora_([AB])\.weight$",k)
            if g: keys.setdefault(g.group(1)+".weight",{}).setdefault(a,{})[g.group(2)]=k
n=0
for name,per in sorted(keys.items()):
    with safe_open(f"{M}/{idx[name]}","pt") as f: w=f.get_tensor(name).float()
    d=torch.zeros_like(w)
    for a,kk in per.items():
        with safe_open(afile(a),"pt") as f: B=f.get_tensor(kk["B"]).float(); A=f.get_tensor(kk["A"]).float()
        d+=ascale(a)*(B@A)
    d/=len(ads); save_file({"t":(w+d).to(torch.bfloat16).contiguous()}, str(ed/f"{name}.safetensors")); n+=1
json.dump({"adapters":ads,"tensors":n,"method":"uniform average of LoRA deltas (seed merge)"}, open(ctrl/"control_0.json","w"), indent=1)
print(ctrl.name, n, "tensors")
