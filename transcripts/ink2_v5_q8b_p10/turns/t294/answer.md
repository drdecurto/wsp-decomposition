```python
import json, re
from fractions import Fraction
from collections import Counter, defaultdict
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]

def loose_parse(s):
    try:
        return json.loads(s)
    except Exception:
        m = re.search(r'\{.*\}', s, re.S)
        if m:
            try: return json.loads(m.group(0))
            except: return None
        return None

def frac(v):
    try:
        return Fraction(str(v))
    except Exception:
        return None

def ans_eq(a, g):
    if not isinstance(a, dict) or not isinstance(g, dict): return False
    if set(a) != set(g): return False
    for k in a:
        fa, fg = frac(a[k]), frac(g[k])
        if fa is None or fg is None or fa != fg: return False
    return True

def facts_eq(a, g):
    if not isinstance(a, dict) or not isinstance(g, dict): return False
    if set(a) != set(g): return False
    for k in a:
        fa, fg = frac(a[k]), frac(g[k])
        if fa is not None and fg is not None:
            if fa != fg: return False
        elif str(a[k]).strip() != str(g[k]).strip():
            # null handling
            if not (a[k] is None and g[k] is None): return False
    return True

combo = Counter()
recoverable = []
for r in rows:
    gold = json.loads(idmap[r['id']]['gold_response'])
    out = loose_parse(r['response'])
    o_status = out.get('status') if isinstance(out, dict) else None
    o_ans = out.get('answer') if isinstance(out, dict) else None
    o_facts = out.get('facts') if isinstance(out, dict) else None
    a_eq = ans_eq(o_ans, gold.get('answer'))
    f_eq = facts_eq(o_facts, gold.get('facts'))
    s_eq = (o_status == gold.get('status'))
    combo[(a_eq, f_eq, s_eq)] += 1
    if r['failure'] is not None:
        # count rows where only one component fails
        fails = sum([not a_eq, not f_eq, not s_eq])
        if fails == 1:
            recoverable.append((r['id'], r['failure'], a_eq, f_eq, s_eq))
print(combo)
print("rows with exactly one failing component:", len(recoverable))
rc = Counter(x[1] for x in recoverable)
print(rc)
```