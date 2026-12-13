```python
# Hypothesis: strength-3 content gains are masked by invalid_json; compute offline fixed accuracy for gen_5 sweep to estimate true potential.
import json, collections, os
from fractions import Fraction
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
PRAC="$WSP_ROOT/wsp/practice/practice.jsonl"

gens={
 "orig": f"{W}/gen_5_original.jsonl",
 "s1": f"{W}/gen_5_s1.jsonl",
 "s2": f"{W}/gen_5_s2.jsonl",
 "s2.5": f"{W}/gen_5_s2.5.jsonl",
 "s3": f"{W}/gen_5_s3.jsonl",
}
rows={k:[json.loads(l) for l in open(p)] for k,p in gens.items()}
ids=list(rows["orig"][0].keys()) and [r["id"] for r in rows["orig"]]
need=set(ids)
gold={}
with open(PRAC) as f:
    for line in f:
        o=json.loads(line)
        if o["id"] in need:
            gold[o["id"]]=o["gold_response"]; need.discard(o["id"])
            if not need: break
print("gold found", len(gold))

def rat_equal(a,b):
    if isinstance(a,str) and isinstance(b,str):
        try: return Fraction(a)==Fraction(b)
        except Exception: return a.strip()==b.strip()
    if isinstance(a,(int,float)) or isinstance(b,(int,float)):
        try: return Fraction(str(a))==Fraction(str(b))
        except Exception: return False
    return a==b

def facts_equal(f1,f2):
    if not isinstance(f1,dict) or not isinstance(f2,dict): return f1==f2
    if set(f1.keys())!=set(f2.keys()): return False
    return all(rat_equal(f1[k],f2[k]) for k in f1)

def grade(resp,g):
    try: r=json.loads(resp)
    except Exception: return "invalid_json"
    try: gobj=json.loads(g)
    except Exception: return "bad_gold"
    if not isinstance(r,dict) or set(r.keys())!={"status","answer","facts","explanation"}: return "wrong_schema"
    if r["status"]!=gobj["status"]: return "wrong_status"
    if not facts_equal(r.get("facts"),gobj.get("facts")): return "wrong_facts"
    if r["status"]=="solved":
        if not facts_equal(r.get("answer"),gobj.get("answer")): return "wrong_answer"
    else:
        if r.get("answer") not in ({},None): return "wrong_answer"
    return None

def fix(txt):
    t=txt.rstrip()
    try: json.loads(t); return t
    except Exception: pass
    for k in range(1,4):
        if t.endswith("}"*k):
            t2=t[:-k].rstrip()
            try:
                json.loads(t2); return t2
            except Exception: continue
    return t

for k,rs in rows.items():
    strict=sum(1 for r in rs if grade(r["response"],gold[r["id"]]) is None)
    fixed=sum(1 for r in rs if grade(fix(r["response"]),gold[r["id"]]) is None)
    failfix=collections.Counter(grade(fix(r["response"]),gold[r["id"]]) for r in rs)
    print(f"{k:6s} n={len(rs)} strict={strict/len(rs):.3f} fixed={fixed/len(rs):.3f} fixed_fails={dict(failfix)}")

# For s3: which views/languages become correct after fix?
byv=collections.defaultdict(lambda:[0,0,0]); byl=collections.defaultdict(lambda:[0,0,0])
for r in rows["s3"]:
    g=gold[r["id"]]
    ok=grade(r["response"],g) is None
    fok=grade(fix(r["response"]),g) is None
    byv[r["view"]][1]+=1; byl[r["language"]][1]+=1
    if ok: byv[r["view"]][0]+=1; byl[r["language"]][0]+=1
    if fok: byv[r["view"]][2]+=1; byl[r["language"]][2]+=1
print("\ns3 strict/fixed by view:")
for k,(s,t,f) in sorted(byv.items(), key=lambda x:-x[1][2]):
    print(f"  {k:18s} {s}/{t} strict, {f}/{t} fixed")
print("\ns3 strict/fixed by language:")
for k,(s,t,f) in sorted(byl.items(), key=lambda x:-x[1][2]):
    print(f"  {k:8s} {s}/{t} strict, {f}/{t} fixed")
```