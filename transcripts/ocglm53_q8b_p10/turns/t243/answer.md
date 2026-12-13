```python
# Recompute per-variant accuracy from gen_3 (A,B,C,D) and gen_4 (A,E,H,F2), paired by id; also wrong_facts on non-boundary
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
def acc_by_variant(genf, metaf):
    meta=json.load(open(W+'/'+metaf))
    rows=[json.loads(l) for l in open(W+'/'+genf)]
    assert len(rows)==len(meta)
    per=collections.defaultdict(lambda:[0,0])
    perstatus=collections.defaultdict(lambda:[0,0])
    for m,r in zip(meta,rows):
        v=m['v']; per[v][0]+=r['correct']; per[v][1]+=1
        perstatus[(v,m['status'])][0]+=r['correct']; perstatus[(v,m['status'])][1]+=1
    return per,perstatus
for genf,metaf in [('gen_3.jsonl','pv_meta.json'),('gen_4.jsonl','pv2b_meta.json')]:
    per,ps=acc_by_variant(genf,metaf)
    print('==',genf)
    for v in sorted(per):
        c,n=per[v]; print(f'  {v}: {c}/{n} = {c/n:.3f}')
    print('  by status:')
    for (v,s),(c,n) in sorted(ps.items()):
        print(f'    {v} {s}: {c}/{n} = {c/n:.3f}')
```