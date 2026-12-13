```python
# Hypothesis: the text is in the response field; inspect failure distribution and exact error details.
import json, os, collections
from fractions import Fraction

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]

print("first rec keys:", list(recs[0].keys()))
r0 = recs[0]
print(json.dumps({k: r0[k] for k in ['id','language','view','family','expected_status','correct','failure','finish_reason','completion_tokens']}, ensure_ascii=False))
print("response type:", type(r0.get('response')))
resp = r0.get('response')
if isinstance(resp, str):
    print("response:", resp[:400])
elif isinstance(resp, dict):
    print("response keys:", list(resp.keys()))
    print(json.dumps(resp, ensure_ascii=False)[:500])
```