```python
# Inspect s2/s3: remaining boundary failures, and whether non-boundary texts changed at all (side-effects)
o={x['id']:x for x in map(json.loads,open('gen_6_original.jsonl'))}
for s in ['2','3']:
    e={x['id']:x for x in map(json.loads,open(f'gen_6_s{s}.jsonl'))}
    nb=[i for i in e if e[i]['view']!='boundary']
    print(s,'nonboundary texts changed:',sum(e[i]['response']!=o[i]['response'] for i in nb),'/',len(nb))
    print(collections.Counter(e[i]['failure'] for i in e if e[i]['view']=='boundary'))
e3={x['id']:x for x in map(json.loads,open('gen_6_s3.jsonl'))}
for x in [x for x in e3.values() if x['view']=='boundary' and x['failure'] in('wrong_facts','invalid_json')][:4]:
    print(x['failure'], x['response'][:250].replace('\n',' '),'\n G:',byid[x['id']]['gold_response'][:160])
```