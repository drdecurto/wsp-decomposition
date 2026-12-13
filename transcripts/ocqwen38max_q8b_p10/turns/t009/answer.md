```python
# Hypothesis: classify wrong_answer into decimal-rounding, unevaluated-expression, and genuinely-wrong math; inspect wrong_facts differences and status patterns.
import json, os, collections, re
from fractions import Fraction

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id = {}
world_by_id = {}
prompt_by_id = {}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r = json.loads(line)
        gold_by_id[r["id"]] = r
        world_by_id[r["id"]] = r.get("world")
        prompt_by_id[r["id"]] = r.get("prompt")

def parse_json(s):
    if not isinstance(s,str): return None
    try: return json.loads(s)
    except Exception:
        t=s.strip()
        if t.startswith(chr(96)*3):
            t=t.strip(chr(96))
            if t.startswith("json"): t=t[4:]
            try: return json.loads(t)
            except Exception: return None
        return None

def try_frac(x):
    if isinstance(x,(int,float)):
        try: return Fraction(x)
        except Exception: return None
    if isinstance(x,str):
        try: return Fraction(x.strip())
        except Exception: return None
    return None

cls = collections.Counter()
ex = collections.defaultdict(list)
fact_issue = collections.Counter()
fact_ex = collections.defaultdict(list)
status_pairs = collections.Counter()

for r in recs:
    if r["correct"]: continue
    resp = parse_json(r["response"])
    gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp is None or gold is None: continue
    fam = r["family"]
    if r["failure"] == "wrong_answer":
        ra, ga = resp.get("answer"), gold.get("answer")
        if not (isinstance(ra,dict) and isinstance(ga,dict)):
            cls["answer_not_dict"] += 1
            continue
        if set(ra)!=set(ga):
            cls["answer_keys_differ"] += 1
            if len(ex["keys"])<6: ex["keys"].append((r["id"], fam, sorted(ra), sorted(ga)))
            continue
        cats=[]
        for k in ga:
            m,g = ra[k], ga[k]
            fm, fg = try_frac(m), try_frac(g)
            if fm is None or fg is None:
                cats.append("nonnumeric")
            elif fm == fg:
                cats.append("equal")
            else:
                # approximate?
                try:
                    rel = abs(float(fm)-float(fg)) / max(abs(float(fg)), 1e-12)
                except OverflowError:
                    rel = float("inf")
                if rel < 1e-4:
                    cats.append("rounding")
                elif "m" in str(m) or "g" in str(m):
                    cats.append("other")
                else:
                    cats.append("wrong_value")
        c = max(set(cats), key=cats.count) if cats else "empty"
        cls[c] += 1
        if len(ex[c])<6:
            ex[c].append((r["id"], r["language"], fam, str(ra)[:120], str(ga)[:120]))
    elif r["failure"] == "wrong_facts":
        rf, gf = resp.get("facts"), gold.get("facts")
        if rf == gf:
            fact_issue["equal_objects_but_failed?"] += 1
            continue
        if not (isinstance(rf,dict) and isinstance(gf,dict)):
            fact_issue["not_dict"] += 1
            continue
        if set(rf)!=set(gf):
            fact_issue["fact_keys_differ"] += 1
            if len(fact_ex["keys"])<6: fact_ex["keys"].append((r["id"], r["language"], r["view"], sorted(rf), sorted(gf)))
            continue
        diffs=[]
        for k in gf:
            if rf[k] != gf[k]:
                fm, fg = try_frac(rf[k]), try_frac(gf[k])
                if fm is not None and fg is not None and fm==fg:
                    diffs.append((k,"numfmt"))
                elif isinstance(gf[k],dict) and isinstance(rf[k],dict):
                    diffs.append((k,"nested"))
                else:
                    diffs.append((k,"value"))
        if diffs:
            fact_issue[",".join(sorted({d for _,d in diffs}))] += 1
            if len(fact_ex["diff"])<8: fact_ex["diff"].append((r["id"], r["language"], r["view"], diffs, str(rf)[:150], str(gf)[:150]))
    elif r["failure"] == "wrong_status":
        status_pairs[(resp.get("status"), gold.get("status"))] += 1

print("answer classes:", cls)
for c in cls:
    print("\n==",c)
    for e in ex[c][:4]: print(e)
print("\nfact issues:", fact_issue)
for c in fact_ex:
    print("\n== fact",c)
    for e in fact_ex[c][:4]: print(e)
print("\nstatus pairs (resp,gold):", status_pairs)
```