```python
# Hypothesis: Examine sample responses in gen1 vs gold_map to understand the exact failure mechanism in original Qwen3-8B.
for i, r in enumerate(gen1[:5]):
    print(f"=== Example {i} ({r['family']}, {r['view']}, {r['language']}, correct={r['correct']}, failure={r['failure']}) ===")
    print("GEN :", repr(r['response'][:250]))
    print("GOLD:", repr(gold_map[r['id']]['gold_response'][:250]))
```