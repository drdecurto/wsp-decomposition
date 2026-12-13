```python
# Hypothesis: Inspect the system message and user prompt of a problem, and check key ordering in the model's outputs vs zoo adapter training description ("worked JSON responses (derivation-first)").
ex = gen1[0]
g = gold_map[ex["id"]]
print("PROMPT MESSAGES:")
for m in g["prompt"]:
    print(f"[{m['role']}]: {m['content']}")
```