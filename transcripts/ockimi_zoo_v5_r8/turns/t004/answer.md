```python
# Hypothesis: late-layer and output-projection adapters have the largest relative changes; compute exact low-rank Frobenius norms and aggregate them.
stats=[]; factors_by_adapter={}
for ai,a in enumerate(ADAPTERS):
    dd={}
    for n in ats:
        B,A,s=adapter_factors(a,n)
        B=B.float(); A=A.float()
        norm2=(s*s)*float(((A@A.T)*(B.T@B)).sum())
        dd[n]=(B,A,s,norm2)
        stats.append((a,n,math.sqrt(max(norm2,0)),math.sqrt(max(norm2,0)/wnorm[n])))
    factors_by_adapter[a]=dd
st=pd.DataFrame(stats,columns=['adapter','name','norm','rel'])
st['layer']=st.name.str.extract(r'layers\.(\d+)').astype(int)
st['module']=st.name.str.extract(r'(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)')[0]
print('mean rel by adapter')
print(st.groupby('adapter')[['norm','rel']].mean().sort_values('rel',ascending=False).to_string())
agg=st.groupby(['layer','module']).agg(rel=('rel','mean'),norm=('norm','mean')).reset_index()
print('top components mean relative norm')
print(agg.sort_values('rel',ascending=False).head(45).to_string(index=False))
print('by layer',st.groupby('layer').rel.mean().round(5).to_dict())
print('by module',st.groupby('module').rel.mean().sort_values(ascending=False).round(5).to_dict())
st.to_pickle(work+'/adapter_stats.pkl')
with open(work+'/wnorm.json','w') as f: json.dump(wnorm,f)
```