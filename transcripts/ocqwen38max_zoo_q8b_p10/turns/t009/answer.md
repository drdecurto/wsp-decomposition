```python
import json, collections
from fractions import Fraction

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

def frac(s):
    try:
        return Fraction(str(s))
    except Exception:
        return None

cat = collections.Counter()
examples = collections.defaultdict(list)
for r in recs:
    if r["failure"] != "wrong_answer": continue
    gold = json.loads(rows[r["id"]]["gold_response"])
    try:
        resp = json.loads(r["response"])
    except Exception:
        cat["unparseable"] += 1
        continue
    if resp.get("status") != gold["status"]:
        cat["status_differs"] += 1
        continue
    if gold["status"] != "solved":
        cat["nonsolved_but_wrong_answer"] += 1
        continue
    ga, ra = gold["answer"], resp.get("answer", {})
    if set(ga) != set(ra):
        cat["key_mismatch"] += 1
        if len(examples["key_mismatch"])<3: examples["key_mismatch"].append((r["id"], ga, ra))
        continue
    kinds = []
    for k in ga:
        gf, rf = frac(ga[k]), frac(ra[k])
        if gf is None or rf is None:
            kinds.append("nonnumeric")
        elif gf == rf:
            kinds.append("string_diff_only")
        elif abs(float(gf - rf)) < 1e-9 * max(1, abs(float(gf))):
            kinds.append("float_rounding")
        else:
            kinds.append("value_wrong")
    k = tuple(sorted(set(kinds)))
    cat[str(k)] += 1
    if len(examples[str(k)]) < 3:
        examples[str(k)].append((r["id"], {k2: ga[k2] for k2 in ga}, {k2: ra.get(k2) for k2 in ga}))

print("wrong_answer subcategories:")
for k,v in cat.most_common():
    print(f"{v:4d}  {k}")

for k, exs in examples.items():
    print("\n--- examples", k)
    for eid, ga, ra in exs[:2]:
        print("id", eid)
        print("  gold:", str(ga)[:150])
        print("  resp:", str(ra)[:150])
```