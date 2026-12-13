```python
# Hypothesis: assistant generation begins 66 tokens after the local assistant header, consistent with the fixed no-thinking scaffold; verify and use this alignment.
rr=prac[tf16[0]['id']]
print('row keys',rr.keys())
print('world',rr['world'])
# The completion prefix should begin at 288 for item 0; compare its top-1 stream to tokenized gold.
def gold_of(it): return prac[it['id']]['gold_response'] if it['completion']=='gold' else it['completion']
for i,it in enumerate(tf16):
    ge=tok.encode(gold_of(it)); n=meta2['n_tokens'][i]; best=(-1,None)
    for st in range(max(0,n-len(ge.ids)-100),min(T2.shape[1],n-len(ge.ids)+1)):
        sc=0
        for j,x in enumerate(ge.ids[:-1]):
            if st+j<T2.shape[1] and int(T2[i,st+j,0])==x:sc+=1
        if sc>best[0]:best=(sc,st)
    print(i,'goldlen',len(ge.ids),'n',n,'best',best,'expected',n-len(ge.ids)-1,'head',ge.tokens[:6])
    st=best[1]
    print('preds',[(q,tok.decode([int(T2[i,q,0])])) for q in range(st,min(st+8,T2.shape[1])) if T2[i,q,0]>=0])
```