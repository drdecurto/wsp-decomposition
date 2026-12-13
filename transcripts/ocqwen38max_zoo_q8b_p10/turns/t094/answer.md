```python
# Hypothesis: current edit came from averaging some adapters; inspect zoo info and compare current delta to adapter deltas to decide a better adapter-based edit.
import os, json, torch, collections, math
work = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"

# variables that should exist
try:
    print("ADAPTERS:", ADAPTERS)
except Exception as e:
    print("no ADAPTERS", e)
try:
    for k,v in list(ZOO_INFO.items())[:20]:
        print("\nADAPTER", k)
        print(json.dumps(v, ensure_ascii=False)[:700])
except Exception as e:
    print("no ZOO_INFO", e)

# inspect weird dot files
for f in [".config", ".kq"]:
    p=os.path.join(work,f)
    if os.path.exists(p):
        print("\nDOT", f, os.path.getsize(p))
        try:
            print(open(p).read(1000))
        except Exception as e:
            print("ERR", e)

# inspect backup dir
b=os.path.join(work,"backup_fullview_avg_s1")
if os.path.isdir(b):
    print("\nbackup files:", sorted(os.listdir(b))[:20])
elif os.path.isfile(b):
    print("\nbackup file size", os.path.getsize(b))

# current edited tensors and deltas
names = [
 'model.layers.22.mlp.gate_proj.weight',
 'model.layers.30.mlp.gate_proj.weight',
 'model.layers.30.self_attn.o_proj.weight',
 'model.layers.34.mlp.gate_proj.weight',
 'model.layers.34.mlp.up_proj.weight',
 'model.layers.35.mlp.gate_proj.weight',
 'model.layers.35.mlp.up_proj.weight',
 'model.layers.35.self_attn.o_proj.weight']
cur = {n: load(n) for n in names}
orig = {n: load_original(n) for n in names}
cur_delta = {n: cur[n]-orig[n] for n in names}
for n in names:
    print(n, "cur_delta_norm", float(cur_delta[n].norm()), "orig_norm", float(orig[n].norm()))
```