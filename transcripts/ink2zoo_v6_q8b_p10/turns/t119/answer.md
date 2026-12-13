```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
rows = [json.loads(l) for l in open(work + "/gen_2_s4.jsonl")]
for r in rows:
    if r["failure"] == "invalid_json":
        try:
            j = json.loads(r["response"])
            print("PARSES?!", r["id"])
        except Exception as e:
            resp = r["response"]
            err = str(e)
            print("="*60)
            print(r["id"], r["view"], r["language"], "len", len(resp))
            print("err:", err[:120])
            print("tail:", resp[-260:])
```