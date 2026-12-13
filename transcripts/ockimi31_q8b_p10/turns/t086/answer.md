```python
# Hypothesis: the saved fwd2 records used status-first pretty JSON with 2-space indentation; tokenization differences are due to the local tokenizer's added special tokens option and can be resolved by comparing raw IDs from known generated responses.
# Match original generated response exactly to saved top-k stream for item 0; tf16 may have been actual original completions rather than gold despite file label.
for kind,s in [('orig',byid[tf16[0]['id']]['response']),('gold',prac[tf16[0]['id']]['gold_response'])]:
    ee=tok.encode(s,add_special_tokens=False); ids=ee.ids
    print(kind,'len',len(ids),'head',list(zip(ids[:12],ee.tokens[:12])))
    best=(-1,None,None)
    for st in range(250,300):
        rr=[];ll=[]
        for j,x in enumerate(ids[:40]):
            if st+j>=T2.shape[1]:break
            wh=np.where(T2[0,st+j]==x)[0]
            rr.append(int(wh[0]) if len(wh) else 99)
            ll.append(float(L2[0,st+j,wh[0]]) if len(wh) else -99)
        score=sum(r<20 for r in rr)
        if score>best[0]:best=(score,st,rr)
    print('best',best)
print('default special IDs first compact',tok.encode(prac[tf16[0]['id']]['gold_response']).ids[:3], 'nospecial',tok.encode(prac[tf16[0]['id']]['gold_response'],add_special_tokens=False).ids[:3])
```