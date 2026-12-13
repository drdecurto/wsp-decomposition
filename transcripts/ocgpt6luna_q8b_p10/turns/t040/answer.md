```python
# Hypothesis: test whether the existing layer-35 edit improves exact rational answers specifically; use held-out instance groups across all views and a dose-response sweep.
import os,json,collections
w=os.getcwd()
exclude=set()
for fn in ["baseline_ids.json","paired_check_ids.json","sweep_ids.json"]:
 try: exclude.update(json.load(open(os.path.join(w,fn))))
 except: pass
for fn in os.listdir(w):
 if fn.startswith("gen_") and fn.endswith(".jsonl"):
  try: exclude.update(x["id"] for x in (json.loads(s) for s in open(os.path.join(w,fn))))
  except: pass
bygroup=collections.defaultdict(list)
practice="$WSP_ROOT/wsp/practice/practice.jsonl"
for line in open(practice):
 d=json.loads(line)
 if d["id"] in exclude: continue
 try: g=json.loads(d["gold_response"])
 except: continue
 if g.get("status")=="solved" and any("/" in str(v) for v in g.get("answer",{}).values()):
  bygroup[d["group_id"]].append(d)
# Choose 16 fresh problem instances, eight distinct views each, rotate language; balanced view coverage.
chosen=[]
views=["base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"]
for gid, ds in bygroup.items():
 if len(chosen)>=16: break
 dview={d["view"]:d for d in ds}
 if all(v in dview for v in views):
  # all eight views from one language for comparability, selecting languages in rotation
  langs=sorted(set(d["language"] for d in ds))
  lang=langs[(len(chosen)*5)%len(langs)]
  lm={d["view"]:d for d in ds if d["language"]==lang}
  if all(v in lm for v in views):
   chosen.extend(lm[v] for v in views)
assert len(chosen)==128, (len(chosen),len(bygroup))
ids=[d["id"] for d in chosen]
p=os.path.join(w,"fractional_heldout_ids.json")
json.dump(ids,open(p,"w"))
print("groups",len(set(d["group_id"] for d in chosen)),"languages",dict(collections.Counter(d["language"] for d in chosen)),
      "views",dict(collections.Counter(d["view"] for d in chosen)),"excluded prior ids",len(exclude))
print("file",p)
notes=os.path.join(w,"notes.md")
with open(notes,"a") as f:
 f.write("\n## Handoff findings\n- The existing edit is `model.layers.35.mlp.down_proj.weight`, sparse over 4 selected MLP features; relative Frobenius edit norm 0.00169. Hypothesis: these features influence exact rational formatting.\n- Broad paired generation (512 problems, gen_8): 70/512 correct both original and edited; zero flips. On sweep sample (128, gen_3), every tested strength (-1, 0.5, 1, 2) produced 1 wrong-to-right, 0 right-to-wrong; very weak broad evidence.\n- Prior targeted probe showed token preference differences for slash vs dot, but no compelling overall gain. Using final two passes for held-out rational-answer test; selected 16 unused problem groups × eight views each.\n")
```