```python
# Analyze the last underused high-confidence category: all-natural wrong_facts cases whose only error is q/null or fact scalar typing.
# Also determine whether the null candidate ever emits null, rather than only deleting quotes.
import json,collections,re
for a in ['0.25','0.5','1','1.5']:
    E=[json.loads(x) for x in open(f'gen_9_s{a}.jsonl')]
    stats=collections.Counter(); changed_null=[]
    for e in E:
        o=OO[e['id']]
        try:ej=json.loads(e['response']);oj=json.loads(o['response']);gg=json.loads(R[e['id']]['gold_response'])
        except:continue
        for k,v in gg.get('facts',{}).items():
            if v is None:
                ov=oj.get('facts',{}).get(k);ev=ej.get('facts',{}).get(k)
                stats[(str(ov),str(ev))]+=1
                if ev is None and ov is not None:changed_null.append(e['id'])
    print(a,stats,'new null',changed_null)
# Detailed baseline failure categories with mechanical differences (without changing numbers): exact gold facts but wrong answer, etc.
# List wrong_facts where output facts has same keys and every stated fact matches gold, only null differs.
for r in G:
    if r['failure']!='wrong_facts':continue
    try:o=json.loads(r['response']);gg=json.loads(R[r['id']]['gold_response'])
    except:continue
    if set(o.get('facts',{}))==set(gg.get('facts',{})):
        dif=[(k,o['facts'][k],gg['facts'][k]) for k in gg['facts'] if o['facts'][k]!=gg['facts'][k]]
        if len(dif)<=2:
            print(r['id'],r['family'],r['language'],r['view'],'status',o.get('status'),gg.get('status'),'diff',dif,'ans',o.get('answer'),gg.get('answer'))
```