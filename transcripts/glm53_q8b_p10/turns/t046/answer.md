```python
# Let me look at the actual data to understand what's happening
import json

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load practice data
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        r = json.loads(line)
        practice[r["id"]] = r

# Load generation results  
gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

# Let's look at first few wrong_answer failures in detail
failures = [r for r in gen_data if not r["correct"]]
wrong_answer = [r for r in failures if r["failure"] == "wrong_answer"]

# Print details for first 3 examples
for i in range(min(3, len(wrong_answer))):
    r = wrong_answer[i]
    print(f"=== Example {i+1} ===")
    print(f"ID: {r['id']}")
    print(f"Model Response: {r['response']}")
    
    # Get gold
    p = practice.get(r['id'], {})
    if p:
        print(f"Gold Response: {p.get('gold_response', 'N/A')}")
    
    print(f"Practice item keys: {list(p.keys()) if p else 'N/A'}")
    print()
```