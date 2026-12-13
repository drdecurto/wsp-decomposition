```python
# Hypothesis: exact-answer formatting is a substantial part of the errors, so quantify decimal answers and inspect the output schema before choosing a causal probe.
import json, collections, re

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
gen_path = "$WSP_ROOT/wsp/runs/ocgpt6luna_q8b_p10/work/gen_1.jsonl"
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(gen_path)]
print("failure counts:", collections.Counter(r["failure"] for r in generated))
for failure in ("wrong_answer", "wrong_facts", "wrong_status"):
    examples = [r for r in generated if r["failure"] == failure][:3]
    for r in examples:
        print("\n", failure, r["id"], r["family"], r["view"], r["language"])
        print("gold:", practice[r["id"]]["gold_response"][:250])
        print("response:", r["response"][:350])
```