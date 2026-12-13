```python
# Hypothesis: the existing edit has no demonstrated accuracy benefit; use the final pass for an independent paired check across fresh problems before deciding whether to remove it.
import os,json,collections,random
w=os.getcwd()
seen=set()
for fn in os.listdir(w):
 if fn.startswith("gen_") and fn.endswith(".jsonl"):
  try: seen.update(x["id"] for x in (json.loads(s) for s in open(os.path.join(w,fn))))
  except: pass
rows=[]
for line in open("$WSP_ROOT/wsp/practice/practice.jsonl"):
 d=json.loads(line)
 if d["id"] not in seen: rows.append(d)
rng=random.Random(9182); rng.shuffle(rows)
chosen=[]; groups=set(); strata=collections.Counter()
for d in rows:
 key=(d["family"],d["language"],d["view"])
 if d["group_id"] not in groups and strata[key]<1:
  chosen.append(d); groups.add(d["group_id"]); strata[key]+=1
 if len(chosen)==128: break
if len(chosen)<128:
 for d in rows:
  if d["group_id"] not in groups:
   chosen.append(d); groups.add(d["group_id"])
  if len(chosen)==128: break
assert len(chosen)==128
p=os.path.join(w,"final_check_ids.json")
json.dump([d["id"] for d in chosen],open(p,"w"))
print("fresh prompts",len(chosen),"groups",len(groups),"strata",dict(collections.Counter((d["family"],d["view"]) for d in chosen)))
with open(os.path.join(w,"notes.md"),"a") as f:
 f.write("\n- Pass 9 held-out rational sweep (128): original accuracy 13/128; all candidate strengths -1, 0.5, 1, 2, 4 also 13/128 and paired flips exactly zero at every strength. No evidence for the edit. Preparing final independent paired check before dropping it.\n")
```