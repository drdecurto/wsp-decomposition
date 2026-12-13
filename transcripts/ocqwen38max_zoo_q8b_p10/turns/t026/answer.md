```python
import json, collections
p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

# Look at a few solved-gold wrong_answer failures: print problem, gold answer, model answer
shown = 0
for r in recs:
    if r["failure"] != "wrong_answer": continue
    gold = json.loads(rows[r["id"]]["gold_response"])
    if gold["status"] != "solved": continue
    try: resp = json.loads(r["response"])
    except: continue
    if resp.get("status") != "solved": continue
    # show a compact view
    user = [m for m in rows[r["id"]]["prompt"] if m["role"]=="user"][0]["content"]
    print("="*70)
    print(f"id={r['id'][:12]} fam={r['family']} lang={r['language']} view={r['view']}")
    print("USER:", user[:180].replace("\n"," "))
    print("GOLD answer:", json.dumps(gold["answer"])[:120])
    print("RESP answer:", json.dumps(resp.get("answer"))[:120])
    shown += 1
    if shown >= 8: break
```