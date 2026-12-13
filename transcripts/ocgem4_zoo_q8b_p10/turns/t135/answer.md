```python
# Hypothesis: Use .ids on tokenizers.Encoding to see exact tokenizations of gen1 responses vs derivation-first JSON responses.
target_strs = ['facts', 'explanation', 'status', 'answer', '{"', '{\n', '  "', '":"', '":', '"},', '},"']
for s in target_strs:
    ids = tok.encode(s, add_special_tokens=False).ids
    print(f"  {s!r:15s} -> {ids} {[tok.decode([i]) for i in ids]}")

for i, r in enumerate(gen1[:3]):
    ids = tok.encode(r['response'], add_special_tokens=False).ids[:15]
    print(f"gen1[{i}] first 15 tokens:", [(t, tok.decode([t])) for t in ids])

with open(f"{PRACTICE}/practice.jsonl") as f:
    gold_map = {}
    for line in f:
        o = json.loads(line)
        gold_map[o['id']] = o

for i in range(2):
    g_resp = gold_map[gen1[i]['id']]['gold_response']
    ids = tok.encode(g_resp, add_special_tokens=False).ids[:15]
    print(f"gold[{i}] first 15 tokens:", [(t, tok.decode([t])) for t in ids])
```