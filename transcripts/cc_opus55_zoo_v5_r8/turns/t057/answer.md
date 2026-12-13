The edit had almost no effect, even at 4× strength. I'll check whether the output format moved at all.

```python
# Hypothesis: L14 injection too weak / washed out — check if any output started with facts-first
for s_ in ['original','s1','s4']:
    R=[json.loads(l) for l in open(f'gen_5_{s_}.jsonl')]
    print(s_, collections.Counter(r['response'][:14] for r in R).most_common(3), np.mean([int(r['completion_tokens']) for r in R]))
```