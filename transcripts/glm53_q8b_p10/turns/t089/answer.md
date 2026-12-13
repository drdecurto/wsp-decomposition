Let me analyze the model's responses vs gold responses to identify the failure mechanisms:

```python
# Analyze failure mechanisms in detail
import json

with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    practice = {}
    for line in f:
        row = json.loads(line)
        practice[row['id']] = row

# Load generation results
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    results = [json.loads(line) for line in f]

print(f"Total results: {len(results)}")

# The failure categories
from collections import Counter
fail_counts = Counter(r['failure'] for r in results)
print("\nFailure categories:")
for k, v in fail_counts.items():
    print(f"  {k}: {v}")

# Examine each failure type with examples  
for fail_type in ['wrong_answer', 'wrong_facts', 'wrong_status', 'invalid_json']:
    examples = [r for r in results if r['failure'] == fail_type]
    if not examples:
        continue
    print(f"\n{'='*70}")
    print(f"FAILURE TYPE: {fail_type} ({len(examples)} cases)")
    print(f"{'='*70}")
    for ex in examples[:3]:
        p = practice[ex['id']]
        print(f"\n--- view={ex['view']} lang={ex['language']} family={p['family']} ---")
        print(f"GOLD: {p['gold_response']}")
        print(f"MODEL: {ex['response']}")
```

Now let me understand what's actually happening with these failures:

```python
# Look at the actual generation results file more carefully  
import json

with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    results = [json.loads(line) for line in f]

# Print first few entries to see the full structure
for i in range(min(3, len(results))):
    print(f"\n{'='*70}")
    print(json.dumps(results[i], indent=2)[:2000])
```

Let me look at actual responses the model gave to understand the failure modes:

```python
# Examine response structure and actual completions  
import json

with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    results = [json.loads(line) for line in f]

# Check the structure of results
print("Keys in results[0]:", sorted(results[0].keys()))
print("\nSample values:")
for k in sorted(results[0].keys()):
    print(f"  {k}: {str(results[0][k])[:200]}")
```

Let me now look at what the model produces to understand the failure modes and where they occur:

```python
# Understand gold vs model responses for wrong_answer
import json

with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    practice = {}
    for line in f:
        row = json.loads(line)
        practice[row['id']] = row

with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    results = [json.loads(line) for line in f]

# Look at wrong_answer failures in detail
wa = [r for r in results if r['failure'] == 'wrong_answer']
print(f"wrong_answer failures: {len(wa)}")

# Compare model vs gold for 5 cases  
for i in range(min(5, len(wa))):
    r = wa[i]
    p = practice[r['id']]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={p['family']}")
    print(f"PROBLEM: {p['prompt'][1]['content'][:250]}")
    print(f"\nMODEL RESPONSE: {r['response'][:500]}")
    print(f"\nGOLD RESPONSE: {p['gold_response'][:500]}")
```