```python
# Summarize gen_1 failures by category and inspect gold answer formats in practice data
import json, glob, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
print('practice rows', len(rows))
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
print('gen_1 n',len(g1))
cnt=collections.Counter((r['failure']) for r in g1)
print('failures:',cnt.most_common())
acc=sum(r['correct']=='True' or r['correct'] is True for r in g1)/len(g1)
print('acc',acc)
# breakdown by view and language
for key in ['view','language','family']:
    d=collections.defaultdict(lambda:[0,0])
    for r in g1:
        d[r[key]][1]+=1
        if r['correct'] is True or r['correct']=='True': d[r[key]][0]+=1
    print(key, {k:(v[0],v[1]) for k,v in sorted(d.items())})
# gold answer format samples
import random
random.seed(0)
solved=[r for r in rows if r['view']=='base' and r['language']=='en']
for r in solved[:3]:
    print('GOLD:', r['gold_response'][:300].replace('\n',' '))
    print('FAM:', r['family'])
```