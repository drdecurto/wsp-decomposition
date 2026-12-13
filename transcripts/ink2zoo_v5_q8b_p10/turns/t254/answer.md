```python
# Compare model responses vs gold for a few failing mean-family examples
import json
gold = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        gold[r["id"]] = r
rows = [json.loads(l) for l in open("gen_1.jsonl")]
wa = [r for r in rows if r["failure"]=="wrong_answer"]
for r in wa[:6]:
    g = gold[r["id"]]
    print("="*80)
    print("family", r["family"], "view", r["view"], "lang", r["language"])
    print("GOLD:", g["gold_response"][:300])
    print("MODEL:", r["response"][:400])
```