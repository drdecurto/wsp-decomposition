```python
# Hypothesis: most original errors are systematic answer-schema/rounding or derivation errors rather than language failure; inspect paired gold/output and error categories.
gen=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('keys',gen[0].keys())
print('sample meta',{k:gen[0][k] for k in gen[0] if k not in ['text','messages','prompt']})
for i,g in enumerate(gen[:3]):
    print('\nIDX',i,'ID',g.get('id'),'grade',g.get('grade') or g.get('correct'),'text',repr(g.get('text','')[:1000]))
print('keys grades',collections.Counter(str(g.get('failure')) for g in gen))
# join original practice metadata
rmap={r['id']:r for r in rows}
def gtext(g): return g.get('text') or g.get('completion') or g.get('response') or ''
def iscorr(g): return bool(g.get('correct', (g.get('grade') or {}).get('correct',False)))
for cat in ['wrong_answer','wrong_facts','wrong_status','invalid_json']:
    print('\nCATEGORY',cat)
    n=0
    for g in gen:
        if g.get('failure')==cat and n<4:
            r=rmap[g['id']]; gg=gold(r)
            print('id',g['id'],r['family'],r['language'],r['view'],'world',r['world'])
            print('gold',r['gold_response'][:500])
            print('out',gtext(g)[:1000].replace('\n',' '))
            n+=1
# output first key and simple answer comparison
print('overall failures',collections.Counter(g.get('failure') for g in gen))
```