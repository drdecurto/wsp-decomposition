```python
# Hypothesis: previous teacher-forced item/label files reveal what mechanisms were tested; inspect them and fwd_2 metadata to recover prior analysis state.
import json, pathlib, textwrap

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")

for fname in ["tf_items.json","tf_labels.json","tf2_items.json","tf2_labels.json"]:
    p = WORK/fname
    data = json.loads(p.read_text())
    print(f"\n== {fname} type={type(data).__name__} len={len(data)}")
    if isinstance(data, list):
        for x in data[:5]:
            print(textwrap.shorten(json.dumps(x, ensure_ascii=False), 300))
    elif isinstance(data, dict):
        for k in list(data.keys())[:5]:
            print(k, textwrap.shorten(json.dumps(data[k], ensure_ascii=False), 300))

p = WORK/"fwd_2"/"meta.json"
meta = json.loads(p.read_text())
print("\n== fwd_2 meta ==")
print(json.dumps(meta, ensure_ascii=False)[:3000])
```