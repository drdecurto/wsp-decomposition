```python
# Hypothesis: examine cut_at_max_tokens, invalid_json, wrong_schema, and a spread of wrong_math texts to find a single systematic, locally-fixable mechanism.
import json, os, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r

def show(r, n=350):
    print("\n---", r["id"], r["family"], r["language"], r["view"], "fail:", r["failure"], "tok:", r["completion_tokens"], "finish:", r["finish_reason"])
    print("RESP:", repr(r["response"][:n]))
    print("GOLD:", gold_by_id[r["id"]]["gold_response"][:200])

cats = collections.defaultdict(list)
for r in recs:
    if not r["correct"]:
        cats[r["failure"]].append(r)

for cat in ["cut_at_max_tokens","invalid_json","wrong_schema"]:
    print("="*70, cat, len(cats[cat]))
    for r in cats[cat][:4]:
        show(r)
```