```python
# Hypothesis: product/mean/variance failures may be systematic formatting/interpretation issues; inspect full prompt, gold, and response for representative examples.
import json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id={}; prompt_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line)
        gold_by_id[r["id"]]=r
        prompt_by_id[r["id"]]=r.get("prompt")

def show(rec, max_prompt=1200):
    p = prompt_by_id[rec["id"]]
    user = [m["content"] for m in p if m["role"]=="user"][0]
    system = [m["content"] for m in p if m["role"]=="system"][0]
    print("\n" + "="*80)
    print(rec["id"], rec["family"], rec["language"], rec["view"], "failure:", rec["failure"])
    print("USER:", user[:max_prompt])
    print("\nGOLD:", gold_by_id[rec["id"]]["gold_response"])
    print("\nRESPONSE:", rec["response"][:max_prompt])

# pick one failure per zero-accuracy family and one status failure
wanted = {}
for r in recs:
    if r["correct"]: continue
    key=(r["family"], r["view"], r["failure"])
    if key not in wanted:
        wanted[key]=r
targets=[]
for fam in ["product","mean","variance","energy","rate","affine"]:
    cands=[k for k in wanted if k[0]==fam]
    if cands:
        targets.append(wanted[cands[0]])
# one solved vs unbounded status pair
for r in recs:
    if r["failure"]=="wrong_status":
        targets.append(r); break
for t in targets[:6]:
    show(t)
```