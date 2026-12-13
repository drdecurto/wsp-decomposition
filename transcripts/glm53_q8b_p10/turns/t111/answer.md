```python
# gold_response is a dict with answer/facts/explanation/status
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

g = practice[0]["gold_response"]
print(type(g))
print(json.dumps(g, indent=1)[:500])
```</arg_value>Output of your code (Python run 65 of 300, .9 s):```
{"answer": {}, "explanation": "", "facts": {"a": "9", "b": "92805"}, "status": "needs_clarification"}
```


Now I see: `gold_response` is a **dict** with keys `answer, explanation, facts, status` — not a JSON string. That earlier traceback (`TypeError: string indices must be integers`) happened because `practice[i]["gold_response"]` was sometimes a string in some rows.

Let me look at more examples to understand the structure fully.```python
# Examine gold_response structure - it's a dict
import json

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

# Print gold_response for a few problems
for i in [0, 100, 500]:
    p = practice[i]
    g = p["gold_response"]
    print(f"=== Row {i} | status={g['status']} ===")
    print(json.dumps(g, indent=1)[:600])
    print()
```