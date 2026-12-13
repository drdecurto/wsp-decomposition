```python
# Hypothesis: same-problem, different-language pairs (one fraction-correct, one decimal-wrong) control for numbers; build teacher-forced items ending exactly at the decision position.
import json, os, collections
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = {json.loads(line)["id"]: json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))}
gold_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r

def parse_json(s):
    try: return json.loads(s)
    except Exception: return None

# classify rate/affine single-key answer rows
cat_by_id={}
for rid, r in recs.items():
    if r["family"] not in ("rate","affine"): continue
    resp=parse_json(r["response"]); gold=parse_json(gold_by_id[rid]["gold_response"])
    if not resp or not gold: continue
    ga=gold.get("answer"); ra=resp.get("answer")
    if not (isinstance(ga,dict) and isinstance(ra,dict) and set(ga)==set(ra) and len(ga)==1): continue
    k=list(ga)[0]
    try: gm=Fraction(str(ga[k])); rm=Fraction(str(ra[k]))
    except: continue
    if r["correct"] and "/" in str(ga[k]): cat="frac"
    else:
        try: rel=abs(float(rm)-float(gm))/abs(float(gm))
        except: rel=9
        cat="dec" if ("." in str(ra[k]) and rel<1e-3) else None
    if cat: cat_by_id[rid]=(cat, r["group_id"], r["view"], k)

# find same group+view pairs with one frac one dec
by_gv = collections.defaultdict(list)
for rid,(cat,g,v,k) in cat_by_id.items():
    by_gv[(g,v)].append((cat,rid,k))

pairs=[]
for gv, lst in by_gv.items():
    fr=[x for x in lst if x[0]=="frac"]
    de=[x for x in lst if x[0]=="dec"]
    if fr and de:
        pairs.append((gv, fr[0], de[0]))
print("paired groups:", len(pairs))
pairs = pairs[:12]

items=[]; labels=[]
for gv, fr, de in pairs:
    for cat, rid, k in (fr, de):
        g=gold_by_id[rid]["gold_response"]
        pat = '"'+k+'":"'
        idx=g.find(pat)
        prefix=g[:idx+len(pat)]
        items.append({"id": rid, "completion": prefix})
        labels.append({"id": rid, "group": cat, "pair": str(gv), "key": k, "gold_value": parse_json(g)["answer"][k], "language": gold_by_id[rid]["language"], "family": gold_by_id[rid]["family"], "view": gold_by_id[rid]["view"]})

with open(os.path.join(work, "tf2_items.json"), "w") as f: json.dump(items, f)
with open(os.path.join(work, "tf2_labels.json"), "w") as f: json.dump(labels, f)
print("items:", len(items))
for l in labels[:6]: print(l)
```