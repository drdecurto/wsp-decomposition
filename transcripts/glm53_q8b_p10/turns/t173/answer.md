```python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

# Let's look at several wrong_answer failures in detail
failures = [d for d in gen if not d["correct"] and d["failure"] == "wrong_answer"]

print("=" * 80)
print("DETAILED FAILURE ANALYSIS")
print("=" * 80)

for i, d in enumerate(failures[:5]):
    p = practice[d["id"]]
    print(f"\n--- Failure {i+1} ---")
    print(f"family: {p['family']}, language: {p['language']}, view: {p['view']}")
    print(f"world: {json.dumps(p['world'], ensure_ascii=False)[:300]}")
    print(f"MODEL RESPONSE (first 500 chars):")
    print(d["response"][:500])
    print(f"\nGOLD RESPONSE (first 500 chars):")
    print(p["gold_response"][:500] if isinstance(p["gold_response"], str) else json.dumps(p["gold_response"])[:500])
    print()
``````python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

# Let's look at several wrong_answer failures in detail
failures = [d for d in gen if not d["correct"] and d["failure"] == "wrong_answer"]

print("=" * 80)
print("DETAILED FAILURE ANALYSIS")
print("=" * 80)

for i, d in enumerate(failures[:5]):
    p = practice[d["id"]]
    print(f"\n--- Failure {i+1} ---")
    print(f"family: {p['family']}, language: {p['language']}, view: {p['view']}")
    print(f"world: {json.dumps(p['world'], ensure_ascii=False)[:300]}")
    print(f"MODEL RESPONSE (first 500 chars):")
    print(d["response"][:500])
    print(f"\nGOLD RESPONSE (first 500 chars):")
    print(p["gold_response"][:500] if isinstance(p["gold_response"], str) else json.dumps(p["gold_response"])[:500])
    print()
```