```python
# Read dose-response outputs at q/null sites to identify which neurons convert failures without creating invalid JSON.
import json,collections,re,os,numpy as np
orig=[json.loads(x) for x in open('gen_9_original.jsonl')]
OO={r['id']:r for r in orig}
for a in ['0.25','0.5','1','1.5']:
    E=[json.loads(x) for x in open(f'gen_9_s{a}.jsonl')];EE={r['id']:r for r in E}
    print('\nSTRENGTH',a)
    # changed responses on the 20 target sites
    ch=0
    for r,k,p in nullfails:
        o=OO[r['id']];e=EE[r['id']]
        if o['response']!=e['response']:
            ch+=1
            print(r['id'],r['family'],r['language'],'correct',e['correct'],'failure',e['failure'],'O',o['response'][o['response'].find('"facts"'):o['response'].find('"facts"')+150].replace('\n',' '),'E',e['response'][e['response'].find('"facts"'):e['response'].find('"facts"')+150].replace('\n',' '))
    print('changed targets',ch,'all changed',sum(OO[r['id']]['response']!=r['response'] for r in E))
    print('invalid examples')
    for r in E:
        if r['failure']=='invalid_json':print(r['id'],r['family'],r['view'],repr(r['response'][:180]))
# Aggregate all boundary transitions by failure and actual null/q values
for a in ['0.25','0.5','1','1.5']:
    E=[json.loads(x) for x in open(f'gen_9_s{a}.jsonl')]
    ct=collections.Counter()
    for e in E:
        if e['view']!='boundary':continue
        o=OO[e['id']]
        try:oj=json.loads(o['response']);ej=json.loads(e['response']);gg=json.loads(R[e['id']]['gold_response'])
        except:ct['parsefail']+=1;continue
        nk=[k for k,v in gg.get('facts',{}).items() if v is None]
        if nk:
            k=nk[0];ct[(str(oj.get('facts',{}).get(k)),str(ej.get('facts',{}).get(k)))]+=1
    print(a,ct)
```