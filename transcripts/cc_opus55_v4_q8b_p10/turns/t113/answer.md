```python
# Correctness of fraction-format answers at s4, and invalid_json excerpts
R4=[json.loads(l) for l in open(f'{W}/gen_8_s4.jsonl')]; R0={json.loads(l)['id']:json.loads(l) for l in open(f'{W}/gen_8_original.jsonl')}
fr=[r for r in R4 if re.search(r'"answer"\s*:\s*\{[^}]*/',r['response'])]
print('frac answers',len(fr),'correct',sum(r['correct'] for r in fr), 'orig correct on same', sum(R0[r['id']]['correct'] for r in fr))
for r in R4:
    if r['failure']=='invalid_json': print(r['language'], repr(r['response'][:250]))
for r in fr[:4]: print(r['correct'], re.search(r'"answer"\s*:\s*\{[^}]*\}',r['response']).group(0)[:120], '| orig:', re.search(r'"answer"\s*:\s*\{[^}]*\}',R0[r['id']]['response']).group(0)[:80] if re.search(r'"answer"\s*:\s*\{[^}]*\}',R0[r['id']]['response']) else '')
```