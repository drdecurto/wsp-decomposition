```python
import os, json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print("edited:", os.listdir(work + "/edited") if os.path.isdir(work + "/edited") else None)
print(".kq:", os.listdir(work + "/.kq")[:20] if os.path.isdir(work + "/.kq") else None)
print("gen_1.jsonl lines:", sum(1 for _ in open(work + "/gen_1.jsonl")))
print(json.load(open(work + "/tensor_names.json"))[:5] if os.path.exists(work + "/tensor_names.json") else None)
for f in ["sample_A.json", "sample_C.json", "sample_ids.json"]:
    p = work + "/" + f
    print(f, os.path.getsize(p))
```