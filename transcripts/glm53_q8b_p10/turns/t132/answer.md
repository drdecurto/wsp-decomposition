```python

import json
from collections import Counter, defaultdict

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

gen_results = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        gen_results.append(json.loads(line))

correct = [r for r in gen_results if r.get("correct", False)]
incorrect = [r for r in gen_results if not r.get("correct", False)]

# 1) Look at correct cases — what format are the answer values in?
print("=== CORRECT CASES: what format are answer values in? ===")
formats = Counter()
for r in correct:
    try:
        resp = json.loads(r["response"])
    except:
        print("  !! One 'correct' result has unparseable response text")
        continue
    answer = resp.get("answer", {})
    if not answer:
        formats["empty_answer"] += 1
        continue
    for key, value in answer.items():
        if isinstance(value, str):
            if "/" in value:
                formats["fraction_string"] += 1
            elif "." in value:
                formats["decimal_string"] += 1
            else:
                formats["integer_string"] += 1
        elif isinstance(value, (int, float)):
            if isinstance(value, int):
                formats["integer_literal"] += 1
            else:
                formats["float_literal"] += 1

for fmt, count in formats.most_common():
    print(f"  {fmt}: {count}")

print(f"\nCorrect cases by family:")
correct_by_family = Counter(r.get("family", "unknown") for r in correct)
for fam, cnt in correct_by_family.most_common():
    print(f"  {fam}: {cnt}")

# 2) Examine specific correct and incorrect answers — what values are they?
print("\n=== SAMPLE OF CORRECT ANSWER VALUES ===")
for r in correct[:15]:
    try:
        resp = json.loads(r["response"])
        answer = resp.get("answer", {})
        print(f"  {r['family']}/{r['language']}: {answer}")
    except:
        pass

print("\n=== SAMPLE OF INCORRECT (wrong_answer) ANSWER VALUES ===")
wrong_answer = [r for r in incorrect if r.get("failure") == "wrong_answer"]
for r in wrong_answer[:15]:
    try:
        resp = json.loads(r["response"])
        answer = resp.get("answer", {})
        print(f"  {r['family']}/{r['language']}: {answer}")
    except:
        pass

# 3) Look at what the correct answers are — are they all integers?
print("\n=== EXACT RATIONAL FORMAT OF CORRECT ANSWERS ===")
from fractions import Fraction

fraction_types = Counter()
for r in correct:
    try:
        resp = json.loads(r["response"])
        answer = resp.get("answer", {})
        for key, value in answer.items():
            s = str(value)
            if "/" in s:
                fraction_types["fraction"] += 1
            else:
                fraction_types["integer_or_decimal"] += 1
    except:
        pass

for fmt, count in fraction_types.most_common():
    print(f"  {fmt}: {count}")

# 4) What do the gold answers look like for the correct cases?
print("\n=== GOLD ANSWERS FOR CORRECT CASES ===")
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        row = json.loads(line)
        practice[row["id"]] = row

for r in correct[:15]:
    prob = practice.get(r["id"])
    if not prob:
        continue
    try:
        gold = json.loads(prob.get("gold_response", "{}"))
        gold_answer = gold.get("answer", {})
        print(f"  {r['family']}/{r['language']}: {gold_answer}")
    except:
        pass

```