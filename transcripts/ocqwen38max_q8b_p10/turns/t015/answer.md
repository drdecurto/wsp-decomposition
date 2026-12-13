```python
# Hypothesis: build teacher-forced items truncated exactly before the first digit of the answer value, for decimal-failure vs fraction-correct problems, to localize the format decision.
import json, os, collections, re
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = {json.loads(line)["id"]: json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))}
gold_by_id={}; prompt_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r; prompt_by_id[r["id"]]=r["prompt"]

def parse_json(s):
    try: return json.loads(s)
    except Exception: return None
def try_frac(x):
    try: return Fraction(str(x).strip())
    except Exception: return None

dec_items=[]; frac_items=[]
for rid, r in recs.items():
    if r["family"] not in ("rate","affine"): continue
    resp=parse_json(r["response"]); gold=parse_json(gold_by_id[rid]["gold_response"])
    if not resp or not gold: continue
    if r["failure"]=="wrong_answer" and resp.get("facts")==gold.get("facts") and resp.get("status")==gold.get("status"):
        ga=gold["answer"]; ra=resp["answer"]
        if isinstance(ga,dict) and len(ga)==1 and set(ga)==set(ra):
            k=list(ga)[0]
            gm, rm = try_frac(ga[k]), try_frac(ra[k])
            if gm is None or rm is None: continue
            if gm != rm:
                try: rel = abs(float(rm)-float(gm))/abs(float(gm))
                except Exception: continue
                if rel < 1e-4 and "." in str(ra[k]):
                    dec_items.append(rid)
    if r["correct"]:
        ga=gold["answer"]
        if isinstance(ga,dict) and len(ga)==1:
            k=list(ga)[0]
            if "/" in str(ga[k]):
                frac_items.append(rid)

print("decimal failures:", len(dec_items), "fraction correct:", len(frac_items))
# balance languages roughly
def pick(ids, n, families=("rate","affine")):
    by_lang=collections.defaultdict(list)
    for rid in ids: by_lang[gold_by_id[rid]["language"]].append(rid)
    out=[]
    langs=sorted(by_lang)
    i=0
    while len(out)<n and any(by_lang.values()):
        l=langs[i%len(langs)]
        if by_lang[l]: out.append(by_lang[l].pop(0))
        i+=1
    return out

dec_sel = pick(dec_items, 12)
frac_sel = pick(frac_items, 12)
print("dec:", [(gold_by_id[i]['language'], gold_by_id[i]['family']) for i in dec_sel])
print("frac:", [(gold_by_id[i]['language'], gold_by_id[i]['family']) for i in frac_sel])

def trunc_before_value(gold_str, ans_key):
    pat = '"'+ans_key+'":"'
    idx = gold_str.find(pat)
    assert idx>=0, (gold_str[:100], ans_key)
    return gold_str[:idx+len(pat)]

items=[]
labels=[]
for rid in dec_sel+frac_sel:
    g = gold_by_id[rid]["gold_response"]
    ga = parse_json(g)["answer"]
    k = list(ga)[0]
    prefix = trunc_before_value(g, k)
    items.append({"id": rid, "completion": prefix})
    labels.append({"id": rid, "group": "dec" if rid in dec_sel else "frac", "key": k, "gold_value": ga[k], "prefix_tail": prefix[-40:]})

with open(os.path.join(work, "tf_items.json"), "w") as f:
    json.dump(items, f)
with open(os.path.join(work, "tf_labels.json"), "w") as f:
    json.dump(labels, f)
print("items:", len(items))
for lab in labels[:4]: print(lab)
```