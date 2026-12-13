```python
# Hypothesis: Check the system and user prompt of an example, and analyze what the zoo adapters were trained to output ("worked JSON responses (derivation-first)").
ex0 = gold_map[gen1[0]['id']]
print("PROMPT:", json.dumps(ex0['prompt'], ensure_ascii=False, indent=2))
```