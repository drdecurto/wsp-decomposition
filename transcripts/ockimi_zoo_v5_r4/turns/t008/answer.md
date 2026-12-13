```python
# Compactly inspect update geometry and derive candidate eight-tensor consensus edits.
print(df.groupby('proj').norm.mean().round(3).to_string())
print('layer means',df.groupby('layer').norm.mean().round(3).to_dict())
# Cross-adapter cosine per tensor for selected groups (avoid expensive full repeats: cache deltas float32)
groups={'mined':['v2_mined','v2_mined_s1','v2_mined_s2'], 'random':['v2_random','v2_random_s1','v2_random_s2'], 'v4':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
cache={}
for gn,aa in groups.items():
    vals=[]
    for n in adapter_tensors(aa[0]):
        ds=[]
        for a in aa:
            B,A,s=adapter_factors(a,n); ds.append((s*(B@A)).float())
        cs=[]
        for i,j in [(0,1),(0,2),(1,2)]: cs.append(torch.nn.functional.cosine_similarity(ds[i].ravel(),ds[j].ravel(),dim=0).item())
        vals.append((n,np.mean(cs)))
        if gn=='mined': cache[n]=ds[0]
    z=pd.DataFrame(vals,columns=['name','cos']); z['layer']=z.name.str.split('.').str[2].astype(int); z['proj']=z.name.str.split('.').str[-2]
    print('\n',gn,'mean/median',z.cos.mean(),z.cos.median(),'by proj',z.groupby('proj').cos.mean().round(3).to_dict())
    print('top',z.sort_values('cos',ascending=False).head(15).to_string(index=False))
    print('bottom',z.sort_values('cos').head(5).to_string(index=False))
    z.to_csv('cos_'+gn+'.csv',index=False)
# seed-average mined update vs single: shared directions, and magnitude relative base
print('\nBase norms and update relative size for top seed-shared tensors')
z=pd.read_csv('cos_mined.csv').sort_values('cos',ascending=False)
for _,q in z.head(20).iterrows():
    n=q['name']; B,A,s=adapter_factors('v2_mined',n); d=(s*B@A).float(); w=load_original(n)
    print(n,'cos',round(q.cos,3),'d/w',round(float(d.norm()/w.norm()),5),'wnorm',round(float(w.norm()),2))
```