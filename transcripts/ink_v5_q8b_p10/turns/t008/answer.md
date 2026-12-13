```python
import json
file = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
with open(file) as f:
    obj = json.loads(f.readline())
print(obj.keys())
for k in ["expected_status","failure","completion_tokens","finish_reason","correct","id","language","view","family"]:
    print(k, obj.get(k))
# check if there's text response
if "texts" in obj:
    print("texts present, len", len(obj["texts"]))
elif "response" in obj:
    print("response present")
else:
    print("no text key")
```