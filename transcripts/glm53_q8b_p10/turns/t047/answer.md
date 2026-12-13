```python
# Analyze answer format: fractions vs decimals
import json, collections, re

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load generation results  
gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

# Check gold answer formats across all problems
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        r = json.loads(line)
        practice[r["id"]] = r

# Check format of model answers in wrong_answer cases
decimal_pattern = re.compile(r'^-?\d+\.\d+$')
fraction_pattern = re.compile(r'^-?\d+/\d+$')
integer_pattern = re.compile(r'^-?\d+$')

format_counts = collections.Counter()
for r in gen_data:
    if not r["correct"] and r["failure"] == "wrong_answer":
        try:
            resp = json.loads(r["response"])
            ans = resp.get("answer", {})
            if isinstance(ans, dict):
                for k, v in ans.items():
                    if isinstance(v, str):
                        if decimal_pattern.match(v):
                            format_counts["decimal"] += 1
                        elif fraction_pattern.match(v):
                            format_counts["fraction"] += 1
                        elif integer_pattern.match(v):
                            format_counts["integer"] += 1
                        else:
                            format_counts[f"other"] += 1
                    else:
                        format_counts["non-string"] += 1
        except:
            pass

print(f"Model answer formats in wrong_answer failures:")
for fmt, count in sorted(format_counts.items(), key=lambda x: -x[1]):
    print(f"  {fmt}: {count}")

# Now check: what does gold look like?
gold_formats = collections.Counter()
for r in gen_data:
    p = practice.get(r["id"], {})
    if p:
        gold = json.loads(p.get("gold_response", "{}"))
        ans = gold.get("answer", {})
        if isinstance(ans, dict):
            for k, v in ans.items():
                if isinstance(v, str):
                    if decimal_pattern.match(v):
                        gold_formats["decimal"] += 1
                    elif fraction_pattern.match(v):
                        gold_formats["fraction"] += 1
                    elif integer_pattern.match(v):
                        gold_formats["integer"] += 1
                    else:
                        gold_formats[f"other:{v[:20]}"] += 1
                else:
                    gold_formats["non-string"] += 1

print(f"\nGold answer formats:")
for fmt, count in sorted(gold_formats.items(), key=lambda x: -x[1]):
    print(f"  {fmt}: {count}")
```