

```python
import os, json, glob, math, hashlib
import numpy as np
import torch
from safetensors import safe_open

WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
NAMES8 = ['model.layers.22.mlp.gate_proj.weight', 'model.layers.22.mlp.up_proj.weight', 'model.layers.23.mlp.up_proj.weight', 'model.layers.33.mlp.up_proj.weight', 'model.layers.34.mlp.gate_proj.weight', 'model.layers.34.mlp.up_proj.weight', 'model.layers.35.mlp.gate_proj.weight', 'model.layers.35.mlp.up_proj.weight']

print("WORK entries:", sorted(os.listdir(WORK))[:100])
notes_path = os.path.join(WORK, "notes.md")
if os.path.exists(notes_path):
    with open(notes_path, "r", encoding="utf-8") as f:
        notes = f.read()
    print("notes length:", len(notes))
    print("NOTES TAIL:")
    print(notes[-4000:])

def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1<<20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def load_safetensor(path, name):
    with safe_open(path, framework="pt", device="cpu") as f:
        return f.get_tensor(name).float().numpy()

# edited dir
edited_dir = os.path.join(WORK, "edited")
print("edited dir exists:", os.path.isdir(edited_dir))
if os.path.isdir(edited_dir):
    print("edited files:", sorted(os.listdir(edited_dir)))

def rel_l2_cur_vs_orig(name):
    # use load_original and safe_open current edited
    orig = load_original(name).numpy()
    cur = load_safetensor(os.path.join(edited_dir, os.path.basename(name) + ".safetensors"), name)
    return float(np.linalg.norm(cur - orig) / (np.linalg.norm(orig) + 1e-12)), float(np.max(np.abs(cur - orig)))

print("current edited tensor relL2 vs original:")
for n in NAMES8:
    p = os.path.join(edited_dir, os.path.basename(n) + ".safetensors")
    if os.path.exists(p):
        rl, mx = rel_l2_cur_vs_orig(n)
        print(f"{n}: relL2={rl:.6f} maxabs={mx:.8f} sha={sha_file(p)}")
    else:
        print(f"{n}: missing")

# backups
for d in ["best_a1", "best_1", "backup_a1", "a1_backup", "edited_a1"]:
    p = os.path.join(WORK, d)
    if os.path.isdir(p):
        print(f"\nbackup {d}: {sorted(os.listdir(p))}")
        if d == "best_a1":
            same = []
            for n in NAMES8:
                q = os.path.join(p, os.path.basename(n) + ".safetensors")
                if os.path.exists(q):
                    cur = load_safetensor(os.path.join(edited_dir, os.path.basename(n) + ".safetensors"), n)
                    old = load_safetensor(q, n)
                    same.append((n, float(np.max(np.abs(cur - old))), float(np.linalg.norm(cur-old)/np.linalg.norm(old))))
            print("current vs best_a1:")
            for n, mx, rl in same:
                print(f"  {n}: maxabs={mx:.8f} relL2={rl:.6f}")
```