```python
# Test whether the dominant singular component is more reproducible than the full LoRA update.
def top_svd_factor(adapter,name,k=4):
    B,A,s=adapter_factors(adapter,name); B=B.float(); A=A.float()
    Q=A@A.T; P=B.T@B
    eq,Uq=torch.linalg.eigh(Q)
    eq=eq.clamp_min(1e-12)
    R=(Uq*eq.sqrt())@Uq.T
    Ri=(Uq*eq.rsqrt())@Uq.T
    H=s*s*R@P@R
    ev,Z=torch.linalg.eigh(H)
    ix=torch.argsort(ev,descending=True)[:k]
    ev=ev[ix].clamp_min(1e-20); Y=Z[:,ix]
    sig=ev.sqrt()
    U=s*B@R@Y/sig
    V=A.T@Ri@Y
    # columns are unit singular vectors; rank-k delta = U diag(sig) V.T
    return U,sig,V,float((s*s*(R@P@R).diagonal().sum()).item())
svd_cache={}
rec=[]
focus=[n for n in ats if int(n.split('.')[2])>=12]
for name in focus:
    us={}; vs={}; ss={}
    for a in ['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        u,sv,v,en=top_svd_factor(a,name,4); us[a]=u;vs[a]=v;ss[a]=sv
    rec0={'name':name,'layer':int(name.split('.')[2]),'proj':name.replace('model.layers.','').split('.',1)[1]}
    for group,seeds in [('v2',['v2_mined','v2_mined_s1','v2_mined_s2']),('v4',['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'])]:
        vals=[]; uvals=[];vvals=[]
        for i in range(3):
            for j in range(i+1,3):
                a,b=seeds[i],seeds[j]
                uu=float(us[a][:,0]@us[b][:,0]); vv=float(vs[a][:,0]@vs[b][:,0])
                vals.append(abs(uu*vv));uvals.append(abs(uu));vvals.append(abs(vv))
        rec0[group+'_rank1cos']=np.mean(vals);rec0[group+'_ucos']=np.mean(uvals);rec0[group+'_vcos']=np.mean(vvals)
        rec0[group+'_topfrac']=float(ss[seeds[0]][0]**2/(ss[seeds[0]]**2).sum())
    rec.append(rec0)
r1=pd.DataFrame(rec);r1.to_csv(work+'/rank1_consensus.csv',index=False)
print('mean consensus by projection')
print(r1.groupby('proj')[['v2_rank1cos','v2_ucos','v2_vcos','v4_rank1cos','v4_ucos','v4_vcos','v2_topfrac']].mean().round(3).to_string())
print('\ntop v2 reproducible rank1')
print(r1.sort_values('v2_rank1cos',ascending=False)[['name','v2_rank1cos','v2_ucos','v2_vcos','v2_topfrac','v4_rank1cos']].head(25).round(3).to_string(index=False))
print('\ntop v4 reproducible rank1')
print(r1.sort_values('v4_rank1cos',ascending=False)[['name','v4_rank1cos','v4_ucos','v4_vcos','v2_rank1cos']].head(20).round(3).to_string(index=False))
```