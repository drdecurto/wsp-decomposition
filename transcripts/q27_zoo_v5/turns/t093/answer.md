

The current saved edit is exactly the a=1 version (byte-identical to the `best_a1` backup), which is the good one. Let me confirm the story from passes 8–10 and compute per-tensor rank/size for the report before finalizing.

```python
import os, json
import numpy as np
from safetensors import safe_open

WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
NAMES8 = ['model.layers.22.mlp.gate_proj.weight','model.layers.22.mlp.up_proj.weight','model.layers.23.mlp.up_proj.weight','model.layers.33.mlp.up_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']

print("=== PER-TENSOR EDIT SIZE + EFFECTIVE RANK ===")
tot_orig = 0.0; tot_delta = 0.0
for n in NAMES8:
    p = os.path.join(WORK, "edited", os.path.basename(n)+"_.safetensors".replace("_",""))
    p = os.path.join(WORK, "edited", n.split(".")[-1]+"_"+n.split(".")[-2]+"_"+n.split(".")[-3] and os.path.basename(n)+".safetensors")
    # simpler: filename is <tensorname>.safetensors
    p = os.path.join(WORK, "edited", os.path.basename(n)+".safetensors")
    with safe_open(p, framework="pt", device="cpu") as f:
        key = list(f.keys())[0]; cur = f.get_tensor(key).float().numpy()
    orig = load_original(n).float().numpy()
    d = cur - orig
    rl2 = float(np.linalg.norm(d)/np.linalg.norm(orig))
    tot_orig += float(np.linalg.norm(orig)**2); tot_delta += float(np.linalg.norm(d)**2)
    s = np.linalg.svd(d, compute_uv=False)
    e = s/ (np.sum(s)+1e-30)
    eff_rank = int(np.sum(e.cumsum() >= 0.99))
    print(f"{n}: relL2={rl2:.5f} maxabs={np.max(np.abs(d)):.6f} effrank99={eff_rank}/{min(d.shape)}  s[:5]={np.round(s[:5],6).tolist()}")
print(f"GLOBAL relL2(all8)={np.sqrt(tot_delta/tot_orig):.5f}")

def load_jsonl(path):
    out=[]
    with open(path,encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            if line: out.append(json.loads(line))
    return out

def paired(pathO, pathE):
    O={r["id"]:r for r in load_jsonl(pathO)}
    E={r["id"]:r for r in load_jsonl(pathE)}
    common=[i for i in O if i in E]
    wr=rw=0
    for i in common:
        o=O[i]["correct"]; e=E[i]["correct"]
        if (not o) and e: wr+=1
        elif o and (not e): rw+=1
    accO=np.mean([O[i]["correct"] for i in common]); accE=np.mean([E[i]["correct"] for i in common])
    # diff SE for paired
    diff=np.array([int(E[i]["correct"])-int(O[i]["correct"]) for i in common])
    se=np.std(diff,ddof=1)/np.sqrt(len(common))
    return accO,accE,wr,rw,float(np.mean(diff)),float(se)

print("\n=== PAIRED RECAP (edited - original) ===")
for k in [7,8,9,10]:
    po=os.path.join(WORK,f"gen_{k}_original.jsonl"); pe=os.path.join(WORK,f"gen_{k}_edited.jsonl")
    if os.path.exists(po) and os.path.exists(pe):
        accO,accE,wr,rw,mean,se=paired(po,pe)
        print(f"pass{k}: orig={accO:.4f} edit={accE:.4f} mean={mean:+.4f} SE={se:.4f} d/SE={mean/se if se else float('nan'):+.2f} W2R={wr} R2W={rw}")
po=os.path.join(WORK,"gen_transfer-check_original.jsonl"); pe=os.path.join(WORK,"gen_transfer-check_edited.jsonl")
accO,accE,wr,rw,mean,se=paired(po,pe)
print(f"TRANSFER(harness512): orig={accO:.4f} edit={accE:.4f} mean={mean:+.4f} SE={se:.4f} d/SE={mean/se:+.2f} W2R={wr} R2W={rw}")
```