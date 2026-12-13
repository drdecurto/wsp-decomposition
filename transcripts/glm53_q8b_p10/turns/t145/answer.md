```python
import json, collections

# load practice data
P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d
print("practice rows:", len(P))

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# for each row, compare gold vs generated structure
# Look at examples of each failure type: wrong_answer, wrong_facts, wrong_status, cut_at_max_tokens
def show(r):
    p = P[r["id"]]
    print("="*80)
    print(f"id={r['id'][:12]} family={r['family']} view={r['view']} lang={r['language']}")
    print(f"gold response: {p['gold_response'][:500]}")
    print(f"model response: {r['response'][:500]}")
    print(f"finish_reason: {r['finish_reason']}, completion_tokens={r['completion_tokens']}")
    print()

for f in ["wrong_answer", "wrong_facts", "wrong_status", "cut_at_max_tokens"]:
    print(f"\n\n########## FAILURE: {f} ##########")
    seen = set()
    for r in rows:
        if r.get("failure") == f and r["family"] not in seen:
            seen.add(r["family"])
            show(r)
        if len(seen) >= 4:
            break
```