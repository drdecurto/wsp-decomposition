Wait — something important here. Let me look at what the model is actually producing vs. the gold responses. The accuracy is 11% which is terribly low, and I need to understand why before making any edits.

Let me examine the failure cases in detail:```python
# Look at what "wrong_answer" failures actually look like
import json

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

wrong_answer = [d for d in data if d.get("failure") == "wrong_answer"]
print(f"wrong_answer failures: {len(wrong_answer)}")

# Show 5 examples of wrong_answer in detail  
for i, d in enumerate(wrong_answer[:5]):
    print(f"\n{'='*60}")
    print(f"Example {i+1}: id={d['id']}, family={d['family']}, lang={d['language']}")
    print(f"Expected status: {d['expected_status']}")
    print(f"Response: {d['response'][:600]}")
```