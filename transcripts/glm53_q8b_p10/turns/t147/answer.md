```python
import json, collections, re

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# ---- Failure mode taxonomy (deterministic parsing of row data) ----
cat = collections.Counter()
for r in rows:
    if r["correct"]:
        cat["correct"] += 1
    else:
        f = r.get("failure") or "other"
        cat[f] += 1

print("rows:", len(rows), "acc:", round(cat["correct"]/len(rows), 3))
for k, v in sorted(cat.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}  ({100*v/len(rows):.1f}%)")

# view x failure
print("\nfailure x view (count)")
views = sorted(set(r["view"] for r in rows))
failviews = collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"]:
        failviews[r["view"]][r.get("failure") or "other"] += 1
hdr = "view".ljust(14) + "".join(f.rjust(10) for f in ["wrong_answer","wrong_facts","wrong_status","cut_at_max_tokens","invalid_json"])
print(hdr)
for v in views:
    print(v.ljust(14) + "".join(str(failviews[v][x]).rjust(10) for x in ["wrong_answer","wrong_facts","wrong_status","cut_at_max_tokens","invalid_json"]))

# language x failure
print("\nfailure x language (count)")
langs = sorted(set(r["language"] for r in rows))
faillangs = collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"]:
        faillangs[r["language"]][r.get("failure") or "other"] += 1
print("language".ljust(14) + "".join(f.rjust(10) for f in ["wrong_answer","wrong_facts","wrong_status","cut_at_max_tokens","invalid_json"]))
for v in langs:
    print(v.ljust(14) + "".join(str(faillangs[v][x]).rjust(10) for x in ["wrong_answer","wrong_facts","wrong_status","cut_at_max_tokens","invalid_json"]))
```