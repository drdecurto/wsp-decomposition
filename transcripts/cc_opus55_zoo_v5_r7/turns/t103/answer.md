```python
# Full-data detector; check risky negatives: projection ratio and the margin of top1 over best quote token there
w=lda(Xv,Xn); m1=(Xv@w).mean(); s0=Xn@w; m0=np.median(s0); r=(s0-m0)/(m1-m0)
idx=np.argsort(-r)[:15]
for k in idx:
    i,p=neg[k]; ids=TK[i,p]; lp=TL[i,p]
    q=[lp[j] for j in range(20) if ids[j] in qset]
    print(round(r[k],2), repr(tok.id_to_token(int(ids[0]))), 'margin top1-quote', round(lp[0]-(max(q) if q else lp[-1]),1), 'top1 is quote' if ids[0] in qset else '')
```