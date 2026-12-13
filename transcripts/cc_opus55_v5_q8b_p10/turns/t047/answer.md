```python
# Split ceiling accuracy by instruction variant
G5=[json.loads(l) for l in open('gen_5.jsonl')]
for nm,part in [('FR',G5[:128]),('EX',G5[128:])]:
    print(nm, np.mean([g['correct'] for g in part]), Counter(g['failure'] for g in part), Counter((g['family'],g['correct']) for g in part))
print(G5[130]['response'][:500])
```