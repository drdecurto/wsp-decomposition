```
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

for i in range(min(5, len(wa))):
    r = wa[i]
    p = practice[r['id']]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={p['family']}")
    print(f"PROBLEM: {p['prompt'][1]['content'][:250]}")
    print(f"\nMODEL RESPONSE: {r['response'][:500]}")
    print(f"\nGOLD RESPONSE: {p['gold_response'][:500]}")
```