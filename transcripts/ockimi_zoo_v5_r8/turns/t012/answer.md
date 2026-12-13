```python
# Hypothesis: components with high cross-seed delta alignment contain reproducible task circuits, unlike seed noise; rank candidates by shared-signal fraction.
def factor(a,n):
    B,A,s=adapter_factors(a,n); return B.float(),A.float(),float(s)
def fdot(x,y):
    B,A,s=x; C,D,t=y
    return s*t*float(((B.T@C)*(A@D.T)).sum())
triads={'mined':['v2_mined','v2_mined_s1','v2_mined_s2'],
        'random':['v2_random','v2_random_s1','v2_random_s2'],
        'v4c':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
align=[]
for ni,n in enumerate(ats):
    rec={'name':n,'layer':int(n.split('.')[2]),'module':next(m for m in ['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'] if m in n)}
    for gn,aa in triads.items():
        ff=[factor(a,n) for a in aa]
        selfs=[fdot(x,x) for x in ff]
        crosses=[fdot(ff[i],ff[j]) for i,j in [(0,1),(0,2),(1,2)]]
        rec[gn+'_cos']=np.mean(crosses)/math.sqrt(np.mean(selfs)**2) if np.mean(selfs)>0 else 0
        rec[gn+'_signal']=max(0,np.mean(crosses))
        rec[gn+'_frac']=np.mean(crosses)/np.mean(selfs)
        rec[gn+'_norm']=math.sqrt(np.mean(selfs))
    align.append(rec)
al=pd.DataFrame(align)
al['mean_cos']=al[[g+'_cos' for g in triads]].mean(axis=1)
al['mean_frac']=al[[g+'_frac' for g in triads]].mean(axis=1)
al['mean_signal']=al[[g+'_signal' for g in triads]].mean(axis=1)
al['mean_norm']=al[[g+'_norm' for g in triads]].mean(axis=1)
al['score']=al.mean_signal/al.mean_norm # shared norm, units delta
print('cos summaries',al[[g+'_cos' for g in triads]].describe().round(3).to_string())
print('\nTop cross-seed cosine')
print(al.sort_values('mean_cos',ascending=False)[['layer','module','mean_cos','mined_cos','random_cos','v4c_cos','mean_frac','mean_norm']].head(35).round(4).to_string(index=False))
print('\nTop absolute shared norm')
print(al.sort_values('score',ascending=False)[['layer','module','mean_cos','mean_frac','mean_norm','score']].head(40).round(4).to_string(index=False))
al.to_pickle(work+'/alignment.pkl')
with open(work+'/notes.md','a') as f:f.write('\nOriginal dev512 acc 16.8%; wrong_answer329, facts52,status37. By family affine56%,rate37%,energy5.6%,mean/product/variance0. Main exact-rational and arithmetic/modeling failures.\n')
```