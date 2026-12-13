```python
# Examine gold_response structure across families and statuses
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

def get_gold(p):
    g = p["gold_response"]
    if isinstance(g, str):
        g = json.loads(g)
    return g

# Show a gold response for each status type
shown = set()
for p in practice:
    g = get_gold(p)
    s = g.get("status", "?")
    if s not in shown:
        shown.add(s)
        print(f"=== status={s} | family={p['family']} | view={p['view']} ===")
        print(json.dumps(g, indent=1)[:600])
        print()

# Distribution of statuses across families
print("\nStatus by family:")
fam_status = {}
for p in practice:
    g = get_gold(p)
    fam_status.setdefault(p["family"], Counter())[g.get("status", "?")] += 1
for fam, c in fam_status.items():
    print(f"  {fam}: {dict(c)}")

# How are answer values formatted? (fraction strings, integers, decimals?)
formats = Counter()
for p in practice:
    g = get_gold(p)
    if g.get("status") == "solved":
        for v in g.get("answer", {}).values():
            if isinstance(v, str):
                if "/" in v:
                    formats["fraction_str"] += 1
                elif "." in v:
                    formats["decimal_str"] += 1
                else:
                    formats["int_str"] += 1
            else:
                formats[type(v).__name__] += 1
print("\nAnswer value formats (solved):", dict(formats))
```