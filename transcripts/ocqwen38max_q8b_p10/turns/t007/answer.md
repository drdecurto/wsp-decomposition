```python
# Hypothesis: most wrong_answer failures may be numeric-format mismatches rather than math errors; quantify by parsing responses and comparing to gold with Fraction equality.
import json, os, collections
from fractions import Fraction

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"

gold_by_id = {}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r = json.loads(line)
        gold_by_id[r["id"]] = r

recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]

def parse_json(s):
    if not isinstance(s, str): return None
    try:
        return json.loads(s)
    except Exception:
        # try strip code fences
        t=s.strip()
        if t.startswith("```"):
            t=t.strip("`")
            if t.startswith("json"): t=t[4:]
            try: return json.loads(t)
            except Exception: return None
        return None

def try_frac(x):
    if isinstance(x,(int,float)): 
        try: return Fraction(x)
        except Exception: return None
    if isinstance(x,str):
        s=x.strip()
        try: return Fraction(s)
        except Exception: return None
    return None

def equal_fact(a,b):
    if a == b: return True
    fa, fb = try_frac(a), try_frac(b)
    if fa is not None and fb is not None and fa == fb: return True
    return False

def deep_equal(a,b, numeric_ok=True):
    if isinstance(a,dict) and isinstance(b,dict):
        if set(a)!=set(b): return False
        return all(deep_equal(a[k],b[k],numeric_ok) for k in a)
    if isinstance(a,list) and isinstance(b,list):
        return len(a)==len(b) and all(deep_equal(x,y,numeric_ok) for x,y in zip(a,b))
    if numeric_ok: return equal_fact(a,b)
    return a==b

stats = collections.Counter()
answer_num_equal_but_string_diff = 0
answer_wrong_math = 0
answer_key_mismatch = 0
facts_num_equal = 0
facts_wrong = 0
examples = {"numfmt":[], "math":[], "facts":[], "status":[], "schema":[]}

for r in recs:
    if r["correct"]:
        stats["correct"] += 1
        continue
    failure = r["failure"]
    stats[failure] += 1
    resp = parse_json(r["response"])
    gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp is None:
        continue
    if failure == "wrong_answer":
        ra, ga = resp.get("answer"), gold.get("answer")
        if isinstance(ra,dict) and isinstance(ga,dict):
            if set(ra)!=set(ga):
                answer_key_mismatch += 1
                if len(examples["schema"])<5: examples["schema"].append((r["id"],r["language"],r["view"],str(ra)[:120],str(ga)[:120]))
            else:
                # check each key: numeric equal?
                numeq=True; any_string_diff=False
                for k in ga:
                    if not equal_fact(ra[k],ga[k]): numeq=False
                    elif ra[k]!=ga[k]: any_string_diff=True
                if numeq:
                    answer_num_equal_but_string_diff += 1
                    if len(examples["numfmt"])<8: examples["numfmt"].append((r["id"],r["language"],r["family"],str(ra)[:160],str(ga)[:160]))
                else:
                    answer_wrong_math += 1
                    if len(examples["math"])<8: examples["math"].append((r["id"],r["language"],r["view"],r["family"],str(ra)[:160],str(ga)[:160]))
        else:
            answer_key_mismatch += 1
    elif failure == "wrong_facts":
        rf, gf = resp.get("facts"), gold.get("facts")
        if isinstance(rf,dict) and isinstance(gf,dict) and set(rf)==set(gf):
            if deep_equal(rf,gf,numeric_ok=True):
                facts_num_equal += 1
                if len(examples["facts"])<8: examples["facts"].append((r["id"],r["language"],str(rf)[:160],str(gf)[:160]))
            else: facts_wrong += 1
        else: facts_wrong += 1
    elif failure == "wrong_status":
        if len(examples["status"])<8: examples["status"].append((r["id"],r["language"],r["view"],resp.get("status"),gold.get("status")))

print(stats)
print("wrong_answer breakdown: num_equal_fmt:", answer_num_equal_but_string_diff, "wrong_math:", answer_wrong_math, "key_mismatch:", answer_key_mismatch)
print("wrong_facts: numeric_equal:", facts_num_equal, "other:", facts_wrong)
for cat, ex in examples.items():
    print("\n==", cat, len(ex))
    for e in ex[:5]:
        print(e)
```