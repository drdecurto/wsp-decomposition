```python
# Risk check: value-internal digit positions followed by '.' or '/' (fractions/decimals) -- would the push truncate them?
pr=[]
negidx={pp:k for k,pp in enumerate(neg)}
for i,it in enumerate(items):
    c=tok.encode(it['completion']).ids; n=M['n_tokens'][i]
    st=None
    for k in range(4):
        s_=n-k-len(c)
        if np.mean([TK[i,s_+j-1,0]==c[j] for j in range(1,len(c))])>0.95: st=s_;break
    toks=[tok.id_to_token(x) for x in c]
    for j in range(len(c)-1):
        if toks[j].isdigit() and toks[j+1] in('.','/'):
            p=st+j
            if (i,p) in negidx:
                k=negidx[(i,p)]; ids=TK[i,p]; lp=TL[i,p]
                q=[lp[jj] for jj in range(20) if ids[jj] in qset]
                pr.append((round(r[k],2), round(lp[0]-(max(q) if q else lp[-1]),1)))
print(len(pr), sorted(pr,reverse=True)[:15])
```