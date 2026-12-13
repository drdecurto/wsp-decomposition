```python
# Inspect work artifacts: gen_1.jsonl summary, diag_ids.json, adapter_norm2.json, edited dir
import os, json
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
with open(W+'/diag_ids.json') as f:
    diag = json.load(f)
print(type(diag), len(diag) if hasattr(diag,'__len__') else '')
print(str(diag)[:500])
with open(W+'/adapter_norm2.json') as f:
    an = json.load(f)
print(type(an), len(an) if hasattr(an,'__len__') else '')
print(str(an)[:300])
print('edited dir:', os.listdir(W+'/edited') if os.path.isdir(W+'/edited') else None)
print('.kq:', os.listdir(W+'/.kq')[:10] if os.path.isdir(W+'/.kq') else None)
```