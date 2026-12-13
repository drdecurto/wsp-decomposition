```python
# Deep analysis of wrong_answer failures - compare with gold
import json, collections, fractions

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load practice data for gold responses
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

failures = [r for r in gen_data if not r["correct"]]
wrong_answer = [r for r in failures if r["failure"] == "wrong_answer"]
print(f"Wrong answer failures: {len(wrong_answer)}")

# Now analyze: is the model's numerical answer correct (just wrong format)?
correct_value_wrong_format = 0
wrong_value = 0
parse_error = 0

for r in wrong_answer:
    try:
        # Parse model's response
        resp = json.loads(r["response"])
        model_ans = resp.get("answer", {})
        
        # Get gold answer
        gold = json.loads(practice[r["id"]]["gold_response"])
        gold_ans = gold.get("answer", {})
        
        # Compare answer keys
        if set(model_ans.keys()) != set(gold_ans.keys()):
            wrong_value += 1
            continue
        
        # Check each answer value
        all_match = True
        for k in gold_ans:
            if str(model_ans.get(k, "")) != str(gold_ans[k]):
                all_match = False
                break
        
        if all_match:
            correct_value_wrong_format += 1
        else:
            wrong_value += 1
            
    except Exception as e:
        parse_error += 1

print(f"Correct value, wrong format: {correct_value_wrong_format}")
print(f"Wrong numerical value: {wrong_value}")
print(f"Parse errors: {parse_error}")
```