```python
# Hypothesis: Inspect files in WORK, ZOO_INFO, and summarize gen1 results to see what was discovered so far.
print("Files in WORK:", os.listdir(WORK))
print("ADAPTERS:", ADAPTERS)
for a, info in ZOO_INFO.items():
    print(f"  {a}: {info.get('description', info)}")
print("\ngen1 count:", len(gen1))
from collections import Counter
print("gen1 keys:", gen1[0].keys())
print("gen1 correct:", sum(r['correct'] for r in gen1), "/", len(gen1))
for k in ['invalid_json', 'wrong_schema', 'wrong_status', 'wrong_facts', 'wrong_answer', 'cut_at_max_tokens']:
    if k in gen1[0]:
        print(f"  {k}: {sum(bool(r.get(k)) for r in gen1)}")
```