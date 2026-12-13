```python

import json

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load practice problems to get gold responses
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        row = json.loads(line)
        practice[row["id"]] = row

print(f"Loaded {len(practice)} practice problems")

# Load generation results
gen_results = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        gen_results.append(json.loads(line))

# For wrong_answer cases, compare model response vs gold response
wrong_answer = [r for r in gen_results if r.get("failure") == "wrong_answer"]

for r in wrong_answer[:5]:
    prob = practice.get(r["id"])
    if not prob:
        continue
    
    print("=" * 70)
    print(f"ID: {r['id']}, Family: {r['family']}, Lang: {r['language']}, View: {r['view']}")
    
    # Parse model response to get answer value
    model_answer = {}
    try:
        model_resp = json.loads(r["response"])
        model_answer = model_resp.get("answer", {})
    except:
        pass
    
    # Parse gold response to get answer value
    gold_answer = {}
    try:
        gold_resp = json.loads(prob.get("gold_response", "{}"))
        gold_answer = gold_resp.get("answer", {})
    except:
        pass
    
    print(f"Model answer: {model_answer}")
    print(f"Gold answer:  {gold_answer}")
    
    # Show the explanation from gold response to understand what computation is expected
    gold_explanation = prob.get("gold_response", "")
    if isinstance(gold_explanation, str):
        # Try to parse as JSON and extract explanation
        try:
            ge = json.loads(gold_explanation)
            gold_explanation = ge.get("explanation", "")
        except:
            pass
    
    print(f"\nGold explanation:\n{gold_explanation}")

```