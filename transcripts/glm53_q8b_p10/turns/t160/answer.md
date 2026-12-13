```python
import json, collections
from fractions import Fraction

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d

def parse_num(v):
    """Parse a JSON value into a Fraction, or None."""
    if v is None: return None
    if isinstance(v, bool): return None
    if isinstance(v, int): return Fraction(v)
    if isinstance(v, float):
        # try to interpret the float as an exact decimal
        s = repr(v)
        if 'e' in s or 'E' in s: return None
        if '.' not in s: s += '.0'
        whole, frac = s.split('.')
        sign = 1
        if whole.startswith('-'):
            sign = -1; whole = whole[1:]
        num = int(whole + frac) if (whole + frac).isdigit() else None
        den = 10**len(frac)
        return Fraction(sign*num, den) if num is not None else None
    if isinstance(v, str):
        s = v.strip()
        try: return Fraction(s)
        except Exception: return None
    return None

# For every wrong_answer row, determine:
#  (a) right value but decimal format ("near-miss")
#  (b) wrong value entirely
# and check whether the model's answer dict keys match gold's.
stats = collections.Counter()
examples = collections.defaultdict(list)
for r in rows:
    if r.get("failure") != "wrong_answer":
        continue
    gold = P[r["id"]]
    g = json.loads(gold["gold_response"])
    try:
        m = json.loads(r["response"])
    except Exception:
        stats["unparseable_model_response"] += 1
        continue
    ma, ga = m.get("answer"), g.get("answer")
    if not isinstance(ma, dict) or not isinstance(ga, dict) or len(ga) == 0:
        stats["structure_issue"] += 1
        continue
    # gold answer keys
    gkeys = set(ga.keys())
    mkeys = set(ma.keys()) if isinstance(ma, dict) else set()
    if gkeys != mkeys:
        stats["answer_keys_mismatch"] += 1
        examples["answer_keys_mismatch"].append((r, g, m))
        continue
    # compare values
    same_val = True
    for k in gkeys:
        mv = parse_num(ma.get(k))
        gv = parse_num(ga.get(k))
        if mv is None or gv is None or mv != gv:
            same_val = False
            break
    if same_val:
        stats["right_value_wrong_format"] += 1
        examples["right_value_wrong_format"].append((r, g, m))
    else:
        stats["wrong_value"] += 1
        examples["wrong_value"].append((r, g, m))

print("wrong_answer sub-analysis:")
for k, v in stats.most_common():
    print(f"  {k}: {v}")
print()

# Show 3 examples of each interesting category
for cat in ["right_value_wrong_format", "wrong_value", "answer_keys_mismatch"]:
    print(f"### {cat} ###")
    for (r, g, m) in examples[cat][:3]:
        print(f"  family={r['family']} view={r['view']} lang={r['language']}")
        print(f"  model answer: {m.get('answer')}")
        print(f"  gold answer:   {g.get('answer')}")
    print()
```