```python
# Hypothesis: the weak broad edit may help only on fractional/rational answers; quantify its dose response and identify suitable unseen-in-probe practice instances for the final sweep.
import os,json
w=os.getcwd()
def rows(n): return [json.loads(x) for x in open(os.path.join(w,n))]
base=rows("gen_3_original.jsonl")
for s in ["-1","0.5","1","2"]:
 r=rows("gen_3_s"+s+".jsonl")
 print("s",s,"gain",sum(y["correct"]-x["correct"] for x,y in zip(base,r)),
       "w2r",sum(not x["correct"] and y["correct"] for x,y in zip(base,r)),
       "r2w",sum(x["correct"] and not y["correct"] for x,y in zip(base,r)),
       "responses_changed",sum(x.get("response")!=y.get("response") for x,y in zip(base,r)))
# Determine available practice prompts by family and answer type (fractional answers); exclude all already probed IDs.
practice="$WSP_ROOT/wsp/practice/practice.jsonl"
exclude=set()
for fn in ["baseline_ids.json","paired_check_ids.json","sweep_ids.json"]:
 try: exclude.update(json.load(open(os.path.join(w,fn))))
 except: pass
items=[]
for line in open(practice):
 d=json.loads(line)
 if d["id"] in exclude: continue
 try: g=json.loads(d["gold_response"])
 except: continue
 ans=g.get("answer",{})
 if g.get("status")=="solved" and any("/" in str(v) for v in ans.values()):
  items.append((d["id"],d.get("family"),d.get("language"),d.get("view"),ans))
print("fractional pool",len(items),"examples",items[:12])
```