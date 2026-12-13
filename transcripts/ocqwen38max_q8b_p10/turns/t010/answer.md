```python
# Hypothesis: compute accuracy/failure breakdown by family and view, and dump full prompts/gold/responses for representative failures to understand the mechanism.
import json, os, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id={}
world_by_id={}
prompt_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line)
        gold_by_id[r["id"]]=r
        world_by_id[r["id"]]=r.get("world")
        prompt_by_id[r["id"]]=r.get("prompt")

acc_fv = collections.defaultdict(lambda:[0,0])
fail_fv = collections.defaultdict(collections.Counter)
for r in recs:
    k=(r["family"], r["view"])
    acc_fv[k][1]+=1
    if r["correct"]: acc_fv[k][0]+=1
    else: fail_fv[k][r["failure"]]+=1

print("Accuracy by family (all views):")
fam_agg=collections.defaultdict(lambda:[0,0])
for (fam,view),(c,n) in acc_fv.items():
    fam_agg[fam][0]+=c; fam_agg[fam][1]+=n
for fam,(c,n) in sorted(fam_agg.items()):
    print(f"  {fam}: {c}/{n} = {c/n:.3f}")

print("\nAccuracy by view (all families):")
view_agg=collections.defaultdict(lambda:[0,0])
for (fam,view),(c,n) in acc_fv.items():
    view_agg[view][0]+=c; view_agg[view][1]+=n
for view,(c,n) in sorted(view_agg.items()):
    print(f"  {view}: {c}/{n} = {c/n:.3f}")

print("\nFamily x base-view failures:")
for fam in sorted(set(f for f,v in acc_fv)):
    k=(fam,"base")
    if k in acc_fv:
        print(f"  {fam}: acc {acc_fv[k][0]}/{acc_fv[k][1]} fail={dict(fail_fv[k])}")
```