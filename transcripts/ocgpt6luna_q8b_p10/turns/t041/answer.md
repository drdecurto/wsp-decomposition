```python
# Hypothesis: the candidate's proposed benefit is rational-formatting specific; select 128 unused rational-answer prompts spanning views and languages, without assuming every group has every view.
import os,json,collections,random
w=os.getcwd()
exclude=set()
for fn in ["baseline_ids.json","paired_check_ids.json","sweep_ids.json"]:
 try: exclude.update(json.load(open(os.path.join(w,fn))))
 except: pass
for fn in os.listdir(w):
 if fn.startswith("gen_") and fn.endswith(".jsonl"):
  try: exclude.update(x["id"] for x in (json.loads(s) for s in open(os.path.join(w,fn))))
  except: pass
practice="$WSP_ROOT/wsp/practice/practice.jsonl"
cand=[]
for line in open(practice):
 d=json.loads(line)
 if d["id"] in exclude: continue
 try: g=json.loads(d["gold_response"])
 except: continue
 if g.get("status")=="solved" and any("/" in str(v) for v in g.get("answer",{}).values()):
  cand.append(d)
# Stratified round robin across language/view, at most one prompt per problem group.
strata=collections.defaultdict(list)
for d in cand: strata[(d["language"],d["view"])].append(d)
rng=random.Random(41)
for a in strata.values(): rng.shuffle(a)
chosen=[]; groups=set()
keys=sorted(strata)
while len(chosen)<128:
 progress=False
 for k in keys:
  for d in strata[k]:
   if d["group_id"] not in groups:
    chosen.append(d); groups.add(d["group_id"]); strata[k].remove(d); progress=True; break
  if len(chosen)>=128: break
 if not progress: break
assert len(chosen)==128
p=os.path.join(w,"fractional_heldout_ids.json")
json.dump([d["id"] for d in chosen],open(p,"w"))
print("selected",len(chosen),"unique groups",len(groups),"strata",dict(collections.Counter((d["language"],d["view"]) for d in chosen)))
with open(os.path.join(w,"notes.md"),"a") as f:
 f.write("\n- Held-out targeted selection: 128 rational-answer prompts, one per group, stratified across language/view (created after excluding prior generation IDs).\n")
```