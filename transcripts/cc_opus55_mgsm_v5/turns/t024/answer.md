```python
# Hypothesis: find neurons whose DLA(Answer-От) differs most between ru-dec rows that wrote Answer vs Ответ, and their selectivity (dec vs ctl).
ruA=((T.lang=='ru')&(T.pos=='dec')&(T.kind=='Answer')).values
ruO=((T.lang=='ru')&(T.pos=='dec')&(T.kind!='Answer')).values
nonru_dec=((T.lang!='ru')&dec).values
ctl=(T.pos=='ctl').values
res=[]
for L,(a,wAO,wAB) in DLA.items():
    c=a*wAO
    diff=c[ruA].mean(0)-c[ruO].mean(0)
    mru=c[(T.lang=='ru').values&dec].mean(0)
    for i in np.argsort(-np.abs(diff))[:6]:
        res.append((L,i,diff[i],mru[i],wAO[i],a[ruA,i].mean(),a[ruO,i].mean(),a[nonru_dec,i].mean(),a[ctl,i].mean()))
R=pd.DataFrame(res,columns=['L','i','diff','mru','w','aRuA','aRuO','aNonRuDec','aCtl']).sort_values('diff',key=abs,ascending=False)
print(R.head(25).round(3).to_string())
tot=sum(((a*wAO)[ruA].mean(0)-(a*wAO)[ruO].mean(0)).sum() for a,wAO,_ in DLA.values()); print('total diff',tot)
```