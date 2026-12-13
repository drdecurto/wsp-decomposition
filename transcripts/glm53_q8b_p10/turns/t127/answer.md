```python

import json

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"

practice = {}
with open(practice_path) as f:
    for line in f:
        row = json.loads(line)
        practice[row["id"]] = row

gen_results = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        gen_results.append(json.loads(line))

# Look at a couple of wrong_answer cases with full problem text and gold response
wrong_answer = [r for r in gen_results if r.get("failure") == "wrong_answer"]

for r in wrong_answer[:3]:
    prob = practice.get(r["id"])
    if not prob:
        continue
    
    print("=" * 70)
    print(f"ID: {r['id']}, Family: {r['family']}, Lang: {r['language']}, View: {r['view']}")
    
    # Show the full problem (prompt)
    print(f"\nPROBLEM PROMPT:")
    prompt = prob.get("prompt", [])
    if isinstance(prompt, list):
        for msg in prompt:
            print(f"[{msg.get('role','?')}]: {msg.get('content','')[:2000]}")
    else:
        print(str(prompt)[:2000])
    
    print(f"\nGOLD RESPONSE:")
    print(prob.get("gold_response", "")[:2000])
    
    print(f"\nMODEL RESPONSE:")
    print(r.get("response", "")[:2000])

```