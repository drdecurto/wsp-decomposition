```python
# Confound check: within family, ok rate for frac vs decimal; and 'close' (approx-correct decimal) rate among decimals
D['close']=False
for i,r in D.iterrows():
    pass
src={'g1':{r['id']:r for r in G1},'g5e':{r['id']:r for r in E},'g4s2':{r['id']:r for r in rd('gen_4_s2.jsonl')}}
cl=[]
for r in D.itertuples():
    rr=src[r.src][r.id]; m=json.loads(rr['response'])['answer']; g=json.loads(allp[r.id]['gold_response'])['answer']
    ok=True
    for k,gv in g.items():
        mf=fr(m.get(k)); gf=fr(gv)
        if mf is None or not abs(float(mf-gf))<=1e-3*max(1,abs(float(gf))): ok=False
    cl.append(ok)
D['close']=cl
print(D.groupby(['fam','frac'])[['ok','close']].agg(['mean','count']).round(2))
```