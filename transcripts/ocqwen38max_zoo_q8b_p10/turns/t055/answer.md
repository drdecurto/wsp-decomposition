```python
# Hypothesis: s3 gains are offset by JSON-format explosion; inspect s3 invalid_json and boundary behavior.
import json, collections, os
print(os.getcwd(), os.listdir(".")[:20])

for tag in ["original", "s1", "s2", "s3"]:
    fn = f"gen_3_{tag}.jsonl"
    if not os.path.exists(fn):
        print(fn, "missing"); continue
    rows = [json.loads(l) for l in open(fn)]
    fails = collections.Counter(r.get("failure") for r in rows if not r.get("correct"))
    print(f"== {tag}: acc={sum(r['correct'] for r in rows)/len(rows):.3f} fails={dict(fails)}")
    inv = [r for r in rows if r.get("failure") == "invalid_json"]
    if inv:
        print("  example invalid_json:")
        print("  ", repr(inv[0]["response"][:300]))
    bo = [r for r in rows if r["view"] == "boundary"]
    bc = sum(r["correct"] for r in bo)
    print(f"  boundary correct {bc}/{len(bo)}")
    if bo:
        print("  boundary resp:", repr(bo[0]["response"][:220]))
    print()
```