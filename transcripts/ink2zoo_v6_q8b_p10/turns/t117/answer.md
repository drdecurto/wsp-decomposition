```python
import json, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
rows = [json.loads(l) for l in open(work + "/gen_2_s4.jsonl")]
inv = [r for r in rows if r["failure"] == "invalid_json"]
print(len(inv))
for r in inv[:6]:
    print("="*70)
    print(r["id"], r["view"], r["language"], "tokens:", r["completion_tokens"], "finish:", r["finish_reason"])
    print(r["response"][:400])
```