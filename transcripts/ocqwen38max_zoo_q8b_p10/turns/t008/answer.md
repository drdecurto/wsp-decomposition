```python
import json, collections
from fractions import Fraction

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}

recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

# failure breakdown by view and language
by_view = collections.defaultdict(lambda: collections.Counter())
by_lang = collections.defaultdict(lambda: collections.Counter())
for r in recs:
    by_view[r["view"]][r["failure"] or "ok"] += 1
    by_lang[r["language"]][r["failure"] or "ok"] += 1

print("=== failure by view ===")
for v in sorted(by_view):
    c = by_view[v]
    tot = sum(c.values())
    print(v, tot, dict(c))

print("\n=== failure by language ===")
for L in sorted(by_lang):
    c = by_lang[L]
    tot = sum(c.values())
    print(L, tot, dict(c))

# how well status is done
stat_err = collections.Counter()
for r in recs:
    gold = json.loads(rows[r["id"]]["gold_response"])
    try:
        resp = json.loads(r["response"])
        stat_err[(gold["status"], resp.get("status"))] += 1
    except Exception:
        stat_err[(gold["status"], "PARSE_FAIL")] += 1
print("\n(gold_status, resp_status) counts:")
for k,v in sorted(stat_err.items(), key=lambda x:-x[1]):
    print(k, v)
```