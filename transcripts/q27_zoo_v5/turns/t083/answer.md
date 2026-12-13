

Excellent — this is the key structural fact: my applied edit is **~0.87–0.90 of the full mined-adapter delta** in magnitude and **cosine 0.93–0.95** aligned (essentially the same direction, slightly attenuated). So `a=1` ≈ 89% of what the fine-tune actually does to these 8 tensors, and `a=1.5` ≈ 1.33× the fine-tune (overshoot territory). That tells me the dose question is real and answerable.

Given I **must** use all 10 passes (3 left), here's my plan:
- **Pass 8 (dose, full power):** save `a=1.5` (≈1.33× fine-tune on these tensors) and run `both` on a **fresh** 512 (new practice rows) → does pushing past the fine-tune's own magnitude help or overshoot?
- **Pass 9 (generalization):** `both` at the winning strength on **cleanB (transfer_check, unseen families)** → does it carry over?
- **Pass 10 (consistency):** `both` at the winning strength on a second fresh 512 → robustness of the final choice.

Let me build fresh samples A2/A3 and a robust scaled-edit helper (test it reproduces `a=1` before overwriting).

```python
# Build fresh A2, A3 (512 each, 8 views, balanced) and a scaled-edit helper; verify helper reproduces a=1
import json, os, random
from collections import defaultdict, Counter
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
allrows=[json.loads(l) for l in open(PRACTICE)]
measured=set()
for f in ["diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json","cleanA_ids.json","cleanB_ids.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        for x in json.load(open(p)):
            measured.add(x.get('id') if isinstance(x,dict) else x)
TESTVIEWS={'base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion'}
def build(split,target,seed):
    cand=[r for r in allrows if r['split']==split and r['view'] in TESTVIEWS and r['id'] not in measured]
    cells=defaultdict(list)
    for r in cand: cells[(r['family'],r['view'])].append(r)
    fams=sorted(set(r['family'] for r in cand)); views=sorted(TESTVIEWS)
    order=[(f,v) for f in fams for v in views if cells[(f,v)]]
    ncells=len(order); base=target//ncells; rem=target-base*ncells
    counts={c: base+(1 if i<rem else 0) for i,c in enumerate(order)}
    rng=random.Random(seed); sel=[]
    for c in order:
        lst=cells[c][:]; rng.shuffle(lst); sel.extend(lst[:counts[c]])
    return sel[:target]
A2=build('practice',512,777); A3=build('practice',512,999)
a2ids=[r['id'] for r in A2]; a3ids=[r['id'] for r in A3]
print("A2 n=",len(A2),"overlap:",len(set(a2ids)&measured),"fams:",dict(Counter(r['family'] for r in A2)))
print("A3 n=",len(A3),"overlap:",len(set(a3ids)&measured),"fams:",dict(Counter(r['family'] for r in A3)))
print("A2∩A3:", len(set(a2ids)&set(a3ids)))
json.dump(sorted(a2ids), open(WORK+"/cleanA2_ids.json","w"))
json.dump(sorted(a3ids), open(WORK+"/cleanA3_ids.json","w"))

# helper: compute scaled full tensors for a given a WITHOUT saving
ed = edited()
def scaled_tensors(a):
    out={}
    for name in ed:
        o=load_original(name).float()
        p=os.path.join(WORK,"edited",name+".safetensors")
        with safe_open(p,framework="pt",device="cpu") as sf:
            cur=sf.get_tensor(sf.keys()[0]).float()
        delta=cur-o
        out[name]= (o + a*delta).float()
    return out
# verify a=1 reproduces current
t1=scaled_tensors(1.0)
maxdev=0.0
for name in ed:
    p=os.path.join(WORK,"edited",name+".safetensors")
    with safe_open(p,framework="pt",device="cpu") as sf:
        cur=sf.get_tensor(sf.keys()[0]).float()
    maxdev=max(maxdev, float((t1[name]-cur).abs().max()))
print("a=1 reproduces current edit, maxabs dev =", maxdev)
# report a=1.5 per-tensor relL2
t15=scaled_tensors(1.5)
for name in ed:
    o=load_original(name).float()
    print("  a=1.5", name, "relL2=%.5f"%(float((t15[name]-o).norm()/o.norm())))
```