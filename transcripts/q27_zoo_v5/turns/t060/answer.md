

The robust (cross‑13‑adapter) top‑8 differs from my mined edit: it's **L35.gate, L35.up, L34.up, L34.gate, L33.up, L23.up, L22.up, L22.gate** (higher t‑stat, more seed‑agreement), replacing the mined‑only L25/L29/L30 gates. Let me build this **cleaner consensus direction** (mean delta across all 13 adapters), save it, and prepare a **fresh** representative 128‑set (excluding everything used so far) for a dose‑response sweep.

```python
import os, json, numpy as np, torch
from collections import defaultdict
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
AD=list(globals()['ADAPTERS'])
top8=["model.layers.35.mlp.gate_proj.weight","model.layers.35.mlp.up_proj.weight",
      "model.layers.34.mlp.up_proj.weight","model.layers.34.mlp.gate_proj.weight",
      "model.layers.33.mlp.up_proj.weight","model.layers.23.mlp.up_proj.weight",
      "model.layers.22.mlp.up_proj.weight","model.layers.22.mlp.gate_proj.weight"]
# drop all current edits
for n in edited(): drop_edit(n)
print("after drop:", edited())
# build consensus edit (B): mean delta across 13 adapters
for name in top8:
    Ds=np.stack([adapter_delta(a,name).float().numpy().astype(np.float32) for a in AD],0)
    mean_d=Ds.mean(0)
    o=load_original(name).numpy().astype(np.float32)
    new=(o+mean_d).astype(np.float32)
    save_edit(name, torch.from_numpy(new))
    print("saved", name, "relL2=%.5f"% (np.linalg.norm(mean_d)/(np.linalg.norm(o)+1e-9)))
print("edited now:", edited())
# build FRESH representative 128 (exclude all previously used)
P="$WSP_ROOT/wsp/practice_v2/practice.jsonl"
used=set()
for f in ["both1_ids.json","sweep1_ids.json","sweep2_ids.json"]:
    used|=set(json.load(open(WORK+"/"+f)))
used|={x['id'] for x in json.load(open(WORK+"/tf_items2.json"))}
TESTV={'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}
byfam=defaultdict(list)
for l in open(P):
    r=json.loads(l)
    if r['id'] in used or r['view'] not in TESTV: continue
    byfam[r['family']].append(r)
w={'workrate':16,'rectangle':14,'system':14}; others=[f for f in byfam if f not in w]
sel=[]
rem=128-sum(w.values())
for f in byfam:
    q=w.get(f, rem//len(others))
    pool=byfam[f]; sel+=pool[::max(1,len(pool)//max(1,q))][:q]
# top up to 128
for f in byfam:
    for r in byfam[f]:
        if len(sel)>=128: break
        if r['id'] not in sel: sel.append(r)
    if len(sel)>=128: break
sel=sel[:128]
json.dump([r['id'] for r in sel], open(WORK+"/sweep3_ids.json","w"))
print("\nsweep3 (fresh rep) n=%d fam=%s view=%s langs=%d split=%s"%(
    len(sel), dict(defaultdict(int,{}) or {}), len(set(r['language'] for r in sel)), dict(Counter(r['split'] for r in sel))))
print("fam:", dict(Counter(r['family'] for r in sel)))
```