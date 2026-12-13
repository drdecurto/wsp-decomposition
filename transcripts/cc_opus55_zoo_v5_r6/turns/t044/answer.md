```python
# Decision at position last-1 (after '":'): p(' null') vs p(' "?') by cond, set B
qq=tok.encode(' "?').ids[0]
def lpp(i,p,tid):
    w=np.where(ti[i,p]==tid)[0]; return tl[i,p][w[0]] if len(w) else -30
for c in (0,1):
    idx=np.where((S=='B')&(C==c))[0]
    a=np.array([lpp(i,last[i]-1,nullid[0]) for i in idx]); b=np.array([lpp(i,last[i]-1,qq) for i in idx])
    print(c,'mean lp null',a.mean().round(2),'lp ?',b.mean().round(2),'frac null>?',(a>b).mean())
# A set: top1 at last-1
for c in (0,1):
    idx=np.where((S=='A')&(C==c))[0]
    print(c,collections.Counter(tok.decode([int(ti[i,last[i]-1,0])]) for i in idx).most_common(4))
```