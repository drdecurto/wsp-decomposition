

The a=3 `invalid_json` are **truncated/incomplete JSON** (no `answer`, no closing brace) — not fenced. So the mined direction improves math (wrong_answer 108→60) but at high strength breaks the output contract (41 malformed). The format break is the bottleneck. Let me see exactly *how* they're malformed and compare the same problems at a=1 (free analysis).

```python
import os, json, pickle
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
S1={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_s1.jsonl")}
S3={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_s3.jsonl")}
O ={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_original.jsonl")}
inv=[i for i in S3 if S3[i]['failure']=='invalid_json']
print("a=3 invalid_json n=",len(inv),"| tok dist:", sorted([S3[i]['completion_tokens'] for i in inv])[:10], "...", max(S3[i]['completion_tokens'] for i in inv))
print("max_tokens 512; share of these >400 tok:", sum(1 for i in inv if S3[i]['completion_tokens']>400))
print("\n--- 3 full a=3 invalid_json (same ids at a=1 in parens) ---")
for i in inv[:3]:
    print("====", i, S3[i]['family'], S3[i]['view'], "len a1=%d a3=%d"%(S1[i]['completion_tokens'],S3[i]['completion_tokens']), "a1fail=%s a3fail=%s"%(S1[i]['failure'],S3[i]['failure']))
    print("  A3 FULL:", repr(S3[i]['response']))
```