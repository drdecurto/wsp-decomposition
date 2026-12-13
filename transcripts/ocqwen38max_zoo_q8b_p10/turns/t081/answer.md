```python
# Hypothesis: most invalid_json at higher strengths are fixable by stripping one extra trailing brace; quantify "potential accuracy" offline against practice gold.
import json, collections, os, re
from fractions import Fraction

W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
PRAC="$WSP_ROOT/wsp/practice/practice.jsonl"

# collect ids we need from generation files
files = {
 "gen2_orig":f"{W}/gen_2_original.jsonl",
 "gen2_s4":f"{W}/gen_2_s4.jsonl",
 "gen3_orig":f"{W}/gen_3_original.jsonl",
 "gen3_s2":f"{W}/gen_3_s2.jsonl",
 "gen3_s3":f"{W}/gen_3_s3.jsonl",
 "gen4_orig":f"{W}/gen_4_original.jsonl",
 "gen4_s2.25":f"{W}/gen_4_s2.25.jsonl",
 "gen4_s2.5":f"{W}/gen_4_s2.5.jsonl",
 "gen4_s2.75":f"{W}/gen_4_s2.75.jsonl",
 "gen1":f"{W}/gen_1.jsonl",
}
need=set()
gens={}
for k,p in files.items():
    rows=[json.loads(l) for l in open(p)]
    gens[k]={r["id"]:r for r in rows}
    need.update(gens[k].keys())
print("total ids needed", len(need))

gold={}
with open(PRAC) as f:
    for line in f:
        o=json.loads(line)
        if o["id"] in need:
            gold[o["id"]]=o["gold_response"]
            need.discard(o["id"])
            if not need: break
print("gold found", len(gold))

def rat_equal(a,b):
    if isinstance(a,str) and isinstance(b,str):
        try:
            return Fraction(a)==Fraction(b)
        except Exception:
            return a.strip()==b.strip()
    if isinstance(a,(int,float)) or isinstance(b,(int,float)):
        try: return Fraction(str(a))==Fraction(str(b))
        except Exception: return False
    return a==b

def facts_equal(f1,f2):
    if not isinstance(f1,dict) or not isinstance(f2,dict): return f1==f2
    if set(f1.keys())!=set(f2.keys()): return False
    return all(rat_equal(f1[k],f2[k]) for k in f1)

def grade(resp_text, gold_text):
    try:
        r=json.loads(resp_text)
    except Exception:
        return "invalid_json"
    try:
        g=json.loads(gold_text)
    except Exception:
        return "bad_gold"
    if not isinstance(r,dict) or set(r.keys())!={"status","answer","facts","explanation"}:
        return "wrong_schema"
    if r["status"]!=g["status"]:
        return "wrong_status"
    if not facts_equal(r.get("facts"), g.get("facts")):
        return "wrong_facts"
    if r["status"]=="solved":
        if not facts_equal(r.get("answer"), g.get("answer")):
            return "wrong_answer"
    else:
        if r.get("answer")!={} and r.get("answer") is not None:
            return "wrong_answer"
    return None

def fix_trailing(txt):
    # if strict parse fails with extra data at last char, try removing trailing brace
    t=txt.rstrip()
    try:
        json.loads(t); return t
    except Exception:
        pass
    if t.endswith("}"):
        t2=t[:-1].rstrip()
        try:
            json.loads(t2); return t2
        except Exception:
            pass
    return t

for k,g in gens.items():
    n=len(g); strict=0; fixed=0; fixed_corr=0; inv=0; inv_fixed_corr=0
    fail_fixed=collections.Counter()
    for i,r in g.items():
        resp=r["response"]
        if grade(resp, gold[i]) is None: strict+=1
        f=fix_trailing(resp)
        st=grade(f, gold[i])
        if st is None: fixed+=1
        else: fail_fixed[st]+=1
        if r.get("failure")=="invalid_json":
            inv+=1
            if st is None: inv_fixed_corr+=1
    print(f"{k:12s} n={n} strict_acc={strict/n:.3f} fixed_acc={fixed/n:.3f} invalid={inv} invalid_fixed_correct={inv_fixed_corr} fixed_fails={dict(fail_fixed)}")
```