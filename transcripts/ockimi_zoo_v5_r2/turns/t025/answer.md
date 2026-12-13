```python
# Diagnose the positive boundary/status effect versus the remaining arithmetic/format failures, and compare recipe-specific outputs.
import json, collections, numpy as np, os, re, math
# Join sweep 6 outputs and print transitions at strength 2/3.
go={g['id']:g for g in [json.loads(x) for x in open('gen_6_original.jsonl')]}
for s in ['1','2','3','4']:
    gg={g['id']:g for g in [json.loads(x) for x in open('gen_6_s'+s+'.jsonl')]}
    print('\nSTRENGTH',s)
    for i,g in gg.items():
        if g['correct'] != go[i]['correct']:
            r=rbyid[i]
            print('TRANS',r['family'],r['language'],r['view'],'orig',go[i]['correct'],go[i]['failure'],'new',g['correct'],g['failure'])
            print('gold',r['gold_response'][:180]);print('out',g['response'][:230].replace('\n',' '))
# At strength 2, identify exact answer/status/facts issues separately, including outputs with valid JSON.
for s in ['original','2','3']:
    gg=[json.loads(x) for x in open('gen_6_original.jsonl' if s=='original' else 'gen_6_s'+s+'.jsonl')]
    print('\n',s)
    for fam in ['affine','energy','mean','product','rate','variance']:
        z=[g for g in gg if rbyid[g['id']]['family']==fam]
        print(fam,'correct',sum(g['correct'] for g in z),'fail',collections.Counter(g['failure'] for g in z))
# Look at all boundary outputs at strength 2, especially whether null facts/status are repaired.
gg=[json.loads(x) for x in open('gen_6_s2.jsonl')]
for g in gg:
    r=rbyid[g['id']]
    if r['view']=='boundary' and not g['correct']:
        print('\nBOUNDARY FAIL',r['family'],r['language'],'gold',r['gold_response'][:250], '\nout',g['response'][:350].replace('\n',' '))
        if sum(1 for x in gg[:gg.index(g)+1] if rbyid[x['id']]['view']=='boundary' and not x['correct'])>=5:break
```