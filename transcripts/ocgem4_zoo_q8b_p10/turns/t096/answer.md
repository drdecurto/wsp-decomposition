```python
# Hypothesis: Understand why wrong_answer happens so often (340/512) by comparing the model's generated JSON 'answer', 'facts', and 'explanation' against gold_response from practice.jsonl.
dev_ids = set(r["id"] for r in gen1)
gold_map = {}
with open(f"{PRACTICE}/practice.jsonl") as f:
    for line in f:
        obj = json.loads(line)
        if obj["id"] in dev_ids:
            gold_map[obj["id"]] = obj

# Inspect a few wrong_answer examples across families
for fam in ["mean", "energy", "variance", "product", "affine", "rate"]:
    ex = [r for r in gen1 if r["family"] == fam and r["failure"] == "wrong_answer"][0]
    g = gold_map[ex["id"]]["gold_response"]
    print(f"=== Family: {fam} ({ex['language']}, {ex['view']}) ===")
    print("GOLD:", json.dumps(g, ensure_ascii=False)[:280])
    print("PRED:", ex["response"].replace("\n", " ")[:280])
```