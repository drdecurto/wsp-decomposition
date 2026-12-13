```python
# Deep-dive: variant behaviors (E=reorder, D=reorder+p/q+compute, C=p/q) and gen_1 explanation style; boundary prompt; paired variant accuracy
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}

def attach(gen_file, meta_file):
    rs=[json.loads(l) for l in open(W+'/'+gen_file)]
    m=json.load(open(W+'/'+meta_file))
    occ=collections.defaultdict(int); key2v={}
    for x in m:
        k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
    occ2=collections.defaultdict(int)
    for r in rs:
        k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; r['v']=key2v.get(k,'?')
    return rs
g3=attach('gen_3.jsonl','pv_meta.json'); g4=attach('gen_4.jsonl','pv2b_meta.json')

def acc_by(rs, key):
    t=collections.defaultdict(lambda:[0,0])
    for r in rs:
        k=key(r); t[k][1]+=1; t[k][0]+= (r['correct'] in (True,'True'))
    return {k:(v[0],v[1],round(v[0]/v[1],3)) for k,v in sorted(t.items(),key=str)}
print('gen_3 (A,B,C,D) accuracy by variant:', acc_by(g3, lambda r:r['v']))
print('gen_3 by variant x expected_status:')
print(acc_by(g3, lambda r:(r['v'],r['expected_status'])))
print('gen_4 (A,E,H,F2) by variant:', acc_by(g4, lambda r:r['v']))
print('gen_4 by variant x expected_status:')
print(acc_by(g4, lambda r:(r['v'],r['expected_status'])))

def show(rs, v, fam, n=2, field='response'):
    out=0
    for r in rs:
        if r['v']==v and r['family']==fam and r['expected_status']=='solved' and out<n:
            out+=1
            gold=json.loads(byid[r['id']]['gold_response'])
            print(f'--- v={v} fam={fam} lang={r["language"]} correct={r["correct"]} gold_ans={gold["answer"]}')
            print(r['response'][:700].replace('\n',' | '))
    if out==0: print(f'--- v={v} fam={fam}: none')
print('\n===== E (reorder only) mean/energy:')
show(g4,'E','mean'); show(g4,'E','energy')
print('\n===== D (reorder+p/q+compute) mean/energy/variance/rate:')
show(g3,'D','mean'); show(g3,'D','energy'); show(g3,'D','variance'); show(g3,'D','rate')
print('\n===== C (p/q only) affine/rate/mean:')
show(g3,'C','affine'); show(g3,'C','rate'); show(g3,'C','mean')

print('\n===== gen_1 (original prompt) mean/energy/variance full responses:')
out=0
for r in [json.loads(l) for l in open(W+'/gen_1.jsonl')]:
    if r['family'] in ('mean','energy','variance') and r['expected_status']=='solved' and r['language']=='en' and out<3:
        out+=1
        gold=json.loads(byid[r['id']]['gold_response'])
        print(f'--- fam={r["family"]} view={r["view"]} gold={gold["answer"]} USER: {byid[r["id"]]["prompt"][1]["content"][:150]}')
        print(r['response'][:600].replace('\n',' | '))

print('\n===== boundary (needs) user prompt full:')
for r in rows:
    if r['view']=='boundary' and r['language']=='en':
        print(repr(r['prompt'][1]['content'])); break
```