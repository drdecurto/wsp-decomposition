

```python
import os, json, math
import numpy as np
import torch
from safetensors import safe_open

WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
NAMES8 = ['model.layers.22.mlp.gate_proj.weight', 'model.layers.22.mlp.up_proj.weight', 'model.layers.23.mlp.up_proj.weight', 'model.layers.33.mlp.up_proj.weight', 'model.layers.34.mlp.gate_proj.weight', 'model.layers.34.mlp.up_proj.weight', 'model.layers.35.mlp.gate_proj.weight', 'model.layers.35.mlp.up_proj.weight']

print("=== EDITED FILE KEYS / CURRENT STRENGTH PROXY ===")
def info_path(path):
    out=[]
    with safe_open(path, framework="pt", device="cpu") as f:
        keys=list(f.keys())
        out.append(keys)
    return out

for n in NAMES8:
    p = os.path.join(WORK, "edited", os.path.basename(n) + ".safetensors")
    keys = info_path(p)[0]
    key = keys[0]
    cur = load_safetensor = None
    with safe_open(p, framework="pt", device="cpu") as f:
        cur = f.get_tensor(key).float().numpy()
    orig = load_original(n).float().numpy()
    delta = cur - orig
    rl2 = float(np.linalg.norm(delta) / np.linalg.norm(orig))
    maxabs = float(np.max(np.abs(delta)))
    print(f"{n} key={key} relL2={rl2:.6f} maxabs={maxabs:.8f}")

print("\n=== BEST_A1 COMPARISON ===")
best_a1 = os.path.join(WORK, "best_a1")
if os.path.isdir(best_a1):
    for n in NAMES8:
        pcur = os.path.join(WORK, "edited", os.path.basename(n) + ".safetensors")
        pold = os.path.join(best_a1, os.path.basename(n) + ".safetensors")
        with safe_open(pcur, framework="pt", device="cpu") as f:
            cur = f.get_tensor(list(f.keys())[0]).float().numpy()
        with safe_open(pold, framework="pt", device="cpu") as f:
            old = f.get_tensor(list(f.keys())[0]).float().numpy()
        d = cur - old
        print(f"{n}: cur-vs-best_a1 maxabs={np.max(np.abs(d)):.10f} relL2={np.linalg.norm(d)/np.linalg.norm(old):.8f}")

def load_jsonl(path):
    rows=[]
    with open(path, encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            if line:
                rows.append(json.loads(line))
    return rows

def summarize(path, name):
    rows = load_jsonl(path)
    if not rows:
        print(f"{name}: empty")
        return rows
    print(f"\n{name}: n={len(rows)} fields={list(rows[0].keys())[:15]}")
    # try correct field
    correct_field = None
    for cand in ["correct", "is_correct", "accuracy", "ok", "pass", "graded_correct"]:
        if cand in rows[0]:
            correct_field = cand
            break
    if correct_field:
        acc = np.mean([bool(r[correct_field]) for r in rows])
    else:
        # maybe score
        acc = None
    if acc is not None:
        print(f"  accuracy={acc:.4f}")
    # failure field
    fail_field = None
    for cand in ["failures", "failure", "failure_types", "error", "errors"]:
        if cand in rows[0]:
            fail_field = cand
            break
    if fail_field:
        from collections import Counter
        c=Counter()
        for r in rows:
            v=r[fail_field]
            if isinstance(v, str):
                c[v]+=1
            elif isinstance(v, list):
                for x in v:
                    c[x]+=1
            elif isinstance(v, dict):
                for k,val in v.items():
                    if val:
                        c[k]+=1
        if c:
            print("  failures:", dict(c))
    return rows

print("\n=== PASS 8/9/10 LOGS ===")
for k in [8,9,10]:
    for side in ["original", "edited"]:
        p = os.path.join(WORK, f"gen_{k}_{side}.jsonl")
        if os.path.exists(p):
            rows = summarize(p, f"gen_{k}_{side}")
            # save rows maybe small? don't print all
        else:
            print(f"gen_{k}_{side}: missing")

print("\n=== TRANSFER CHECK LOGS ===")
for side in ["original", "edited"]:
    p = os.path.join(WORK, f"gen_transfer-check_{side}.jsonl")
    if os.path.exists(p):
        summarize(p, f"gen_transfer-check_{side}")
```