```python
# Read full prompt/gold/response for representative failures across families and views.
import json
keep = {}
want_fam = set()
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        row = json.loads(line)
        keep[row["id"]] = row

gen1 = {r["id"]: r for r in [json.loads(l) for l in open("gen_1.jsonl")]}

def show(pid, maxlen=900):
    pr = keep[pid]; g = gen1[pid]
    print("="*70)
    print(pid, pr["family"], pr["language"], pr["view"], "| expected_status", g["expected_status"], "| failure", g["failure"])
    print("-- USER --")
    print(pr["prompt"][1]["content"][:maxlen])
    print("-- GOLD --")
    print(pr["gold_response"][:maxlen])
    print("-- RESPONSE --")
    print(g["response"][:maxlen])

# mean base en
show("1cc62fcc832580c042f3ffe5", 1400)
```