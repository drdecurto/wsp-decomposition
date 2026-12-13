```python
# Quantify baseline errors by family and inspect adapter factor shapes/norms without materializing all full deltas.
print('BASE FAMILY ACCURACY')
for f in sorted(set(r['family'] for r in pr)):
    gg=[g for g in gen if byid[g['id']]['family']==f]
    print(f,len(gg),round(np.mean([g['correct'] for g in gg]),3),Counter(g['failure'] for g in gg))
print('\nBASE VIEW FAILURE TYPES')
for v in sorted(set(r['view'] for r in pr)):
    gg=[g for g in gen if byid[g['id']]['view']==v]
    print(v,len(gg),round(np.mean([g['correct'] for g in gg]),3),Counter(g['failure'] for g in gg))
print('\nADAPTER TENSORS')
ats=adapter_tensors(ADAPTERS[0]); print(len(ats),ats[:14])
for n in ats[:7]:
    B,A,s=adapter_factors(ADAPTERS[0],n)
    print(n,tuple(B.shape),tuple(A.shape),'scale',s,'Bnorm',float(B.norm()),'Anorm',float(A.norm()),'delta_fnorm',float((s*B@A).norm()))
# factor and relative-delta norms by layer and projection for representative recipes
summ=[]
for ad in ['v2_random','v2_mined','v3_random','v3_mined','v4c_8b_s1']:
    for n in adapter_tensors(ad):
        B,A,s=adapter_factors(ad,n)
        # Frobenius norm via small Gram matrices, no full delta
        dn=s*torch.sqrt(((B.T@B)*(A@A.T)).sum())
        parts=n.split('.'); layer=int(parts[2]); proj=parts[4] if 'self_attn' in n else parts[4]
        summ.append((ad,layer,proj,n,float(dn)))
dfs=pd.DataFrame(summ,columns=['adapter','layer','proj','name','dnorm'])
piv=dfs[dfs.adapter=='v4c_8b_s1'].pivot(index='layer',columns='proj',values='dnorm')
print('\nv4c delta Frobenius norms by layer')
print(piv.round(3).to_string())
print('\nTop tensors each recipe')
for ad in dfs.adapter.unique():
    print(ad,dfs[dfs.adapter==ad].nlargest(15,'dnorm')[['layer','proj','dnorm']].round(3).to_dict('records'))
```