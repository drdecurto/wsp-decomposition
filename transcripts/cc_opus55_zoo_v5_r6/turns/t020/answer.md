```python
# Inspect strength-4 outputs: style change, invalid json causes, wins
s4=[json.loads(l) for l in open('gen_2_s4.jsonl')]; o2={json.loads(l)['id']:json.loads(l) for l in open('gen_2_original.jsonl')}
for x in [x for x in s4 if x['failure']=='invalid_json'][:3]+[x for x in s4 if x['correct'] and not o2[x['id']]['correct']][:4]:
    print(x['language'],x['view'],x['failure'],'|',x['response'][:350].replace('\n','\\n')); print()
```