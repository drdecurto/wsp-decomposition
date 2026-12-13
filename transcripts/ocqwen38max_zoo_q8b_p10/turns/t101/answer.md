```python
# Hypothesis: inspect actual gold vs generated responses for the 0%-accuracy families (mean/product/variance/energy) to identify the failure mechanism before designing an edit.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
orig=[json.loads(l) for l in open(work+"/gen_5_original.jsonl") if l.strip()]

# load practice for gold responses keyed by id
prac={}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r=json.loads(line)
        prac[r["id"]]=r

# pick a few mean-family wrong answers
shown=0
for r in orig:
    if r["family"]=="mean" and r.get("failure")=="wrong_answer" and shown<3:
        g=prac.get(r["id"],{})
        print("="*80)
        print("id", r["id"], r["language"], r["view"])
        print("GOLD:", g.get("gold_response","")[:400])
        print("---MODEL:", r["response"][:400])
        shown+=1
```