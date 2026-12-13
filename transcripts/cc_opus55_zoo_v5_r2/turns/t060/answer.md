```python
# Did E2 change key order or decimal use at all?
for s in ['original','s1','s3']:
    G7=[json.loads(l) for l in open(f'gen_7_{s}.jsonl')]
    dec=sum(bool(re.search(r'"answer"\s*:\s*\{[^}]*\d\.\d',g['response'])) for g in G7)
    fr=sum(bool(re.search(r'"answer"\s*:\s*\{[^}]*\d/\d',g['response'])) for g in G7)
    print(s, Counter(korder(g['response'])[:2] for g in G7).most_common(3),'dec',dec,'frac',fr)
```