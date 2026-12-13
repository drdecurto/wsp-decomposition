```python
# Quantify the "?" -> null issue on boundary rows: what does the model write as the missing fact's value and does status match?
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(W+'/'+f)]
    bd=[r for r in rows if r['view']=='boundary']
    c=collections.Counter()
    for r in bd:
        g=json.loads(PM[r['id']]['gold_response'])
        try: m=json.loads(r['response'])
        except: c['unparsed']+=1; continue
        gs=g['status']; ms=m.get('status')
        c[('status',gs,ms)]+=1
        mf=m.get('facts') or {}; gf=g.get('facts') or {}
        for k in gf:
            if gf[k] is None:
                v=mf.get(k)
                c[('missing_val', str(type(v).__name__)+':'+str(v)[:6])]+=1
    print('==',f,'boundary n=',len(bd))
    for k in sorted(c, key=str): print('   ',k,c[k])
```