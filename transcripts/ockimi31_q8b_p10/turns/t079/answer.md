```python
# Hypothesis: forward prompts include a fixed thinking-disabled template extension; recover it by aligning the gold token sequence to saved predictions.
for i,it in enumerate(tf16):
    ee=tok.encode(it['completion'])
    # find longest prefix matching the sequence of actual next-token predictions around assistant opening
    ids=ee.ids
    matches=[]
    for start in range(max(0,meta2['n_tokens'][i]-len(ids)-20),meta2['n_tokens'][i]):
        score=0
        for j,x in enumerate(ids[:min(20,len(ids))]):
            if start+j>=T2.shape[1]:break
            score+=int(x==int(T2[i,start+j,0]))
        matches.append((score,start))
    print(i,'gold toks',len(ids),'best',sorted(matches,reverse=True)[:2], 'goldhead',ee.tokens[:10])
    st=sorted(matches,reverse=True)[0][1]
    print('pred around',[(q,tok.decode([int(T2[i,q,0])]) if T2[i,q,0]>=0 else '-') for q in range(st-2,st+10)])
```