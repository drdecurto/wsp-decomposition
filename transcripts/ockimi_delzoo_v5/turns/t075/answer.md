```python
# Hypothesis: although single-neuron deletion leaves accuracy flat, its token-level transitions show whether the attribution sign was correct and whether a larger coherent set is justified for the final held-out test.
def parse_type_response(r):
    try:
        o=json.loads(r['response']); vals=list(o.get('answer',{}).values())
        if not vals:return 'empty'
        s='|'.join(map(str,vals))
        return 'fraction' if '/' in s else ('decimal' if '.' in s else 'integer')
    except:return 'invalid'
base9={r['id']:r for r in map(json.loads,open(work+'/gen_9_original.jsonl'))}
for s in ['-2','-1','1','2','4']:
    rr={r['id']:r for r in map(json.loads,open(work+f'/gen_9_s{s}.jsonl'))}
    print('\nstrength',s,'changed texts',sum(rr[i]['response']!=base9[i]['response'] for i in rr))
    print('transitions',Counter((parse_type_response(base9[i]),parse_type_response(rr[i])) for i in rr).most_common())
    for i in rr:
        if (base9[i]['correct']!=rr[i]['correct']) or (parse_type_response(base9[i]),parse_type_response(rr[i])) in [('decimal','fraction'),('fraction','decimal')]:
            print(i,base9[i]['family'],base9[i]['language'],base9[i]['view'],'correct',base9[i]['correct'],rr[i]['correct'],'fail',base9[i]['failure'],rr[i]['failure'])
            print('OLD',base9[i]['response'][:260].replace('\n',' '));print('NEW',rr[i]['response'][:260].replace('\n',' '))
```