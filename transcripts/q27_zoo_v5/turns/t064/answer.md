

```python
# Inspect candidate/analysis JSON files and adapter list to reconstruct what current edit is
import json, os
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
for f in ["edit_top8mined.json","cand_v2_mined.json","cand_v4c_8b_s1.json","consensus_all.json","mined_per_tensor.json","robustness_top40.json","top40_names.json"]:
    p=os.path.join(WORK,f)
    try:
        d=json.load(open(p))
        print("="*80)
        print(f, type(d).__name__, "len" , len(d) if hasattr(d,'__len__') else '')
        if isinstance(d, dict):
            print(" keys:", list(d.keys())[:30])
            # if small sample
            for k in list(d.keys())[:5]:
                v=d[k]
                print("  sample", k, type(v).__name__, str(v)[:300])
        elif isinstance(d, list):
            print(" first:", str(d[:5])[:800])
    except Exception as e:
        print(f, "ERR", e)
print("="*80)
print("ADAPTERS:", ADAPTERS if 'ADAPTERS' in globals() else None)
```