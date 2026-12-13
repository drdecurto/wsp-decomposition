```python
# Hypothesis: s3 gains are offset by a JSON-format explosion; inspect s3 invalid_json and boundary behavior.
import json, collections

for tag in ["s2", "s3"]:
    rows = [json.loads(l) for l in open(f"runs/ocqwen38max_zoo_q8b_p10/work/gen_3_{tag}.jsonl")]
    fails = collections.Counter(r.get("failure") for r in rows if not r.get("correct"))
    print(f"== {tag}: acc={sum(r['correct'] for r in rows)/len(rows):.3f} fails={dict(fails)}")
    # show one invalid_json
    inv = [r for r in rows if r.get("failure") == "invalid_json"]
    if inv:
        print("  example invalid_json:")
        print("  ", repr(inv[0]["response"][:300]))
    # boundary examples
    bo = [r for r in rows if r["view"] == "boundary"]
    bc = sum(r["correct"] for r in bo)
    print(f"  boundary correct {bc}/{len(bo)}")
    # show one boundary response
    if bo:
        print("  boundary resp:", repr(bo[0]["response"][:200]))
    print()
```