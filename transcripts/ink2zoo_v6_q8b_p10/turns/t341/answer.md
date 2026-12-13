```python
import json, collections, math
orig={json.loads(l)['id']: json.loads(l) for l in open('gen_3_original.jsonl')}
ed={json.loads(l)['id']: json.loads(l) for l in open('gen_3_edited.jsonl')}
ids=list(ed)
print(len(ids), len(orig))
fo=sum(orig[i]['correct'] for i in ids); fe=sum(ed[i]['correct'] for i in ids)
print('orig',fo,'ed',fe,'diff',fe-fo)
b=sum((not orig[i]['correct']) and ed[i]['correct'] for i in ids); c=sum(orig[i]['correct'] and not ed[i]['correct'] for i in ids)
print('wrong->right',b,'right->wrong',c)
# discordant SE (McNemar)
print('mcnemar z approx', (b-c)/math.sqrt(b+c) if b+c else None)
by=lambda key: collections.Counter((r['language'] if False else 0) for r in [])
for field in ['language','view','family']:
    d=collections.defaultdict(lambda:[0,0,0])
    for i in ids:
        d[ed[i][field]][0]+=orig[i]['correct']; d[ed[i][field]][1]+=ed[i]['correct']; d[ed[i][field]][2]+=1
    print('\n',field)
    for k,(o,e,n) in sorted(d.items()):
        print(k, o, e, 'diff', e-o, 'n', n)
# invalid counts by family/lang
inv=[i for i in ids if ed[i]['failure']=='invalid_json']
print('inv by lang', collections.Counter(ed[i]['language'] for i in inv))
print('inv by view', collections.Counter(ed[i]['view'] for i in inv))
print('inv by family', collections.Counter(ed[i]['family'] for i in inv))
print('finish', collections.Counter(ed[i]['finish_reason'] for i in inv), 'toks mean', sum(ed[i]['completion_tokens'] for i in inv)/len(inv))
```