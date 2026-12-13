```python
# Diagnose the dominant wrong_answer failures: compare generated JSON with gold by status, answer and fact fields, and inspect concise examples.
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
print('keys',gen[0].keys()); print('first grade', {k:gen[0].get(k) for k in gen[0] if k not in ['text','prompt']}); print('text',gen[0].get('text','')[:500])
byid={r['id']:r for r in rows}
print('grade samples')
for g in gen[:3]: print({k:v for k,v in g.items() if k!='text'})
# robustly inspect common fields and aggregate generated status / parseability
print('generated status',collections.Counter(str(g.get('parsed',{}).get('status')) if isinstance(g.get('parsed'),dict) else 'none' for g in gen))
# locate likely output/grade keys
for k in gen[0]:
    if k!='text': print(k,repr(gen[0][k])[:300])
# print 12 wrong answers across families/views, clipping explanations
shown=0
for g in gen:
    if g.get('correct') is False and shown<12:
        r=byid[g['id']]
        print('\n',r['family'],r['language'],r['view'],'OUT',g.get('text','')[:260].replace('\n',' '),'GOLD',r['gold_response'][:260])
        shown+=1
```