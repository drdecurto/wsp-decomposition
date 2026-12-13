```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
print(os.listdir(W))
print(open(W+"/notes.md").read())
print("sample ids:", len(json.load(open(W+"/sample_ids.json"))))
```