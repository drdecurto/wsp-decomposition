```python
# Print actual response fields in gen_1 for boundary failures.
import os, json
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
rows = [json.loads(l) for l in open(os.path.join(work,"gen_1.jsonl"))]
bnd = [r for r in rows if r.get("view")=="boundary" and not r.get("correct")]
print("keys of a row:", list(bnd[0].keys()))
r = bnd[0]
print(json.dumps({k: r[k] for k in ["family","language","failure","expected_status","finish_reason","completion_tokens"]}, ensure_ascii=False))
resp = r["response"]
print("response type:", type(resp))
if isinstance(resp, dict):
    print("resp keys:", list(resp.keys()))
    print("resp:", json.dumps(resp, ensure_ascii=False)[:600])
else:
    print("resp:", str(resp)[:600])
```