```python
# Hypothesis: Print an English prompt and quantify the exact reasons for wrong_answer, wrong_facts, and wrong_status across all 512 gen1 responses.
en_ex = [r for r in gen1 if r["language"] == "en"][0]
g_en = gold_map[en_ex["id"]]
for m in g_en["prompt"]:
    print(f"[{m['role']}]: {m['content']}")

# Check key ordering in gen1 responses!
key_orders = Counter()
for r in gen1:
    try:
        obj = json.loads(r["response"])
        if isinstance(obj, dict):
            key_orders[tuple(obj.keys())] += 1
    except Exception:
        pass
print("\nKey orders in gen1:", dict(key_orders))
```