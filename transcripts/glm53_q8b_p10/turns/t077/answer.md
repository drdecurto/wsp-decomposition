I apologize for the malformed replies. I'll use single code blocks properly now.

````python
# Diagnose wrong_answer failures: compare model response vs gold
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

for i in range(min(4, len(wa))):
    r = wa[i]
    p = practice[r["id"]]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={p['family']}")
    print(f"PROBLEM: {p['prompt'][1]['content'][:250]}")
    print(f"\nMODEL RESPONSE: {r['response'][:600]}")
    print(f"\nGOLD RESPONSE: {str(p.get('gold_response', p.get('reference', '')))[:600]}")
````