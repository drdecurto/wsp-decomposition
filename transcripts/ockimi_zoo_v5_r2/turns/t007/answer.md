```python
# Recompute LoRA consensus with bounded memory; rank the eight tensors by shared, seed-consistent relative change.
import gc
fac_cache.clear(); gc.collect()
try: del w
except: pass
reps=['v2_mined','v2_mined_s1','v2_mined_s2']
records=[]
for ii,n in enumerate(projnames):
    fs=[]
    for a in reps:
        B,A,s=adapter_factors(a,n)
        fs.append((B.float(),A.float(),float(s)))
    Gs=[(B.T@B, A@A.T, s) for B,A,s in fs]
    ns2=[float(s*s*torch.trace(BB@AA)) for BB,AA,s in Gs]
    cs=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        # Trace((s1 B1 A1)(s2 B2 A2)^T)
        inner=fs[i][2]*fs[j][2]*torch.trace((fs[i][0].T@fs[j][0])@(fs[j][1]@fs[i][1].T))
        cs.append(float(inner)/math.sqrt(ns2[i]*ns2[j]))
    w=load_original(n); wn=float(w.norm()); del w
    lay=int(n.split('.')[2]); typ=n.split('.')[-2]
    records.append(dict(name=n,layer=lay,type=typ,norm=float(np.mean(np.sqrt(ns2))),rel=float(np.mean(np.sqrt(ns2)))/wn,cos=float(np.mean(cs))))
    del fs,Gs
    if ii%40==0: gc.collect()
df=pd.DataFrame(records)
df['score']=df.rel*df.cos
print('Top consensus * relative norm:')
print(df.sort_values('score',ascending=False).head(30).to_string(index=False))
print('\nMean by type\n',df.groupby('type')[['norm','rel','cos']].mean())
print('\nRelative norm by layer/type:')
print(df.pivot(index='layer',columns='type',values='rel').round(4).to_string())
df.to_csv('adapter_geometry.csv',index=False)
gc.collect()
print('memory cleanup done')
```