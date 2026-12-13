```python
# Hypothesis: saved fwd2 inputs were the pretty gold objects with a canonical key order; exact reconstruction will expose answer-token gates and their alternatives.
def prettygold(it):
    g=json.loads(prac[it['id']]['gold_response'])
    # preserve reference key order
    return json.dumps(g,ensure_ascii=False,indent=2)
for i,it in enumerate(tf16):
    ee=tok.encode(prettygold(it)); n=meta2['n_tokens'][i]
    best=(-1,None)
    for st in range(max(0,n-len(ee.ids)-100),min(T2.shape[1],n-len(ee.ids)+2)):
        sc=sum(int(T2[i,st+j,0])==x for j,x in enumerate(ee.ids[:min(30,len(ee.ids))]) if st+j<T2.shape[1])
        if sc>best[0]:best=(sc,st)
    print(i,'toklen',len(ee.ids),'n',n,'best',best,'head',ee.tokens[:8])
# Test whether top1 logits were computed after completion reordered to status-first pretty, using actual gold values.
def statuspretty(it):
    g=json.loads(prac[it['id']]['gold_response']); o={'status':g['status'],'answer':g['answer'],'facts':g['facts'],'explanation':g['explanation']}
    return json.dumps(o,ensure_ascii=False,indent=2)
for i in range(3):
    ee=tok.encode(statuspretty(tf16[i])); n=meta2['n_tokens'][i]
    best=(-1,None)
    for st in range(180,310):
        sc=sum(int(T2[i,st+j,0])==x for j,x in enumerate(ee.ids[:min(40,len(ee.ids))]) if st+j<T2.shape[1])
        if sc>best[0]:best=(sc,st)
    print('statuspretty',i,len(ee.ids),n,best,ee.tokens[:12])
```