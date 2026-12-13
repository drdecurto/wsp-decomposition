```python
# Parse baseline generations and classify the dominant failures by status, arithmetic, schema and language.
gen1=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('keys',gen1[0].keys())
print('example',str(gen1[0])[:1800])
byid={r['id']:r for r in rows}
print('grade counts',collections.Counter(str(g.get('grade')) for g in gen1))
print('correct?',collections.Counter(g.get('correct') for g in gen1))
for g in gen1[:8]:
    r=byid[g['id']]
    print('\n',r['id'],r['family'],r['language'],r['view'],'grade',g.get('grade'),'correct',g.get('correct'))
    print('WORLD',str(r['world'])[:500]);print('GOLD',str(r['gold_response'])[:400]);print('OUT',g.get('text','')[:600])
```