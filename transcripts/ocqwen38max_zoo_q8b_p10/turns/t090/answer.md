```python
# Hypothesis: v4c mixture adapters introduce prose/format contamination; average only task-JSON adapters (v2/v3) may give content/status gains with fewer invalid JSON. Backup current edit then save task-only average.
import os, json, torch, shutil, gc
os.chdir("$WSP_ROOT/wsp")
WORKTOP="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"

# backup current edited tensors
src=f"{WORKTOP}/edited"
dst=f"{WORKTOP}/backup_fullview_avg_s1"
if not os.path.exists(dst):
    shutil.copytree(src, dst)
    print("backup done to", dst)
else:
    print("backup exists", dst)

selected = [
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
    "model.layers.22.mlp.gate_proj.weight",
    "model.layers.34.mlp.gate_proj.weight",
    "model.layers.35.self_attn.o_proj.weight",
    "model.layers.35.mlp.up_proj.weight",
    "model.layers.34.mlp.up_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
]
task_only = ['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2','v3_mined','v3_random']
print("task_only adapters:", task_only)

for name in selected:
    orig = load_original(name)
    avg = torch.zeros_like(orig, dtype=torch.float32)
    cnt = 0
    for a in task_only:
        try:
            delta = adapter_delta(a, name)
            avg += delta
            cnt += 1
            del delta
        except Exception as e:
            print("fail", a, name, e)
    avg /= max(cnt,1)
    new = orig + avg  # strength 1 = average
    save_edit(name, new)
    rel = float(avg.norm() / (orig.norm()+1e-12))
    print(f"{name}: cnt={cnt} avg_norm={float(avg.norm()):.4f} rel={rel:.6f}")
    del orig, avg, new
    gc.collect()

print("edited now:", edited())

# write sweep ids file top-level if missing
confirm = json.load(open(f"{WORKTOP}/runs/ocqwen38max_zoo_q8b_p10/work/confirm_ids.json"))
with open(f"{WORKTOP}/confirm_ids_file.json","w") as f:
    json.dump(confirm,f)
print("confirm file ready", len(confirm))
```