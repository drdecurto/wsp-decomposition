```python
# Hypothesis: inspect a generation row and practice gold to identify exact grading mismatches driving wrong_answer/wrong_facts.
import json, os, collections
work="runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(f"{work}/gen_1.jsonl")]
r=rows[0]
print("keys:", sorted(r.keys()))
for k,v in r.items():
    s=str(v)
    print(k, ":", s[:300].replace("\n","\\n"))

# find one wrong_answer and one wrong_facts
wa=[r for r in rows if r.get("failure")=="wrong_answer"]
wf=[r for r in rows if r.get("failure")=="wrong_facts"]
print("\nwrong_answer example id", wa[0]["id"])
print("response:", wa[0]["response"][:600])
print("\ngold_response?" , "gold_response" in wa[0])
if "gold_response" in wa[0]: print(wa[0]["gold_response"][:600])
if "expected" in wa[0]: print("expected", str(wa[0]["expected"])[:600])

print("\nwrong_facts example id", wf[0]["id"])
print("response:", wf[0]["response"][:600])
if "gold_response" in wf[0]: print("gold:", wf[0]["gold_response"][:600])
```