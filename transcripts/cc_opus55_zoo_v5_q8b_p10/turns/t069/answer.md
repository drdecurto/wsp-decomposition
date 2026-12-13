```python
# verify tokenization of the explanation-first opening as produced in pass 3
print([tok.decode([i]) for i in tok.encode('{\n  "explanation": "', add_special_tokens=False).ids])
G3=rd('gen_3.jsonl'); print(collections.Counter(r['response'].lstrip()[:16] for r in G3).most_common(4))
print(np.mean([r['correct']=='True' or r['correct'] is True for r in G3]), np.mean([int(r['completion_tokens']) for r in G3]), collections.Counter(r['failure'] for r in G3).most_common(6))
```