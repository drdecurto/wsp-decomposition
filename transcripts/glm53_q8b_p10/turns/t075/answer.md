```
# Compare model vs gold responses to find the exact gap
import json

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

practice = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        p = json.loads(line)
        practice[p["id"]] = p

wa = [r for r in results if r.get("failure") == "wrong_answer"]
print(f"wrong_answer failures: {len(wa)}")

# Find cases where model response is short and readable
for i in range(0, min(5, len(wa))):
    r = wa[i]
    p = practice[r["id"]]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={p['family']}")
    print(f"PROBLEM: {p['prompt'][1]['content'][:300]}")
    print(f"\nMODEL RESPONSE: {r['response']}")
    print(f"\nGOLD RESPONSE: {p['gold_response']}")
```