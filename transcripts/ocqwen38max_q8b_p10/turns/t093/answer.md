```python
# Read full notes and current edited state to recover prior progress.
import os, json
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
print(open(os.path.join(work, "notes.md")).read())
print("\nedited dir:", os.listdir(os.path.join(work, "edited")) if os.path.isdir(os.path.join(work,"edited")) else None)
print("\ntf files sizes:")
for f in ["tf_items.json","tf_labels.json","tf2_items.json","tf2_labels.json","tf3_items.json","tf4_items.json","tf4_labels.json","tf5_items.json","tf5_labels.json"]:
    p=os.path.join(work,f)
    if os.path.exists(p):
        d=json.load(open(p))
        print(f, type(d).__name__, len(d), str(d)[:300].replace("\n"," "))
```