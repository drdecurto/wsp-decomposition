```python
# Separate within-recipe seed agreement from cross-recipe agreement and rank candidate tensors for an arithmetic-focused v4 consensus edit.
rec=[]
for n in names0:
    l=int(n.split('.')[2]); mod=module_name(n)
    vals={}
    for label,grp in [('mined',seedgroups[0]),('random',seedgroups[1]),('v4',seedgroups[2])]:
        cs=[delta_cos(grp[i],grp[j],n) for i in range(3) for j in range(i)]
        vals[label]=np.mean(cs)
    rec.append({'name':n,'layer':l,'module':mod,**vals,
                'v4_rel':np.mean([summary[a][n][0]/orig_norm[n] for a in seedgroups[2]])})
dr=pd.DataFrame(rec)
print(dr.groupby('module')[['mined','random','v4','v4_rel']].mean().round(3).to_string())
print('\nTop v4 seed-consistent')
dr['v4score']=dr.v4.clip(0)*dr.v4_rel
print(dr.sort_values('v4score',ascending=False).head(35).round(4).to_string(index=False))
print('\nLayer 30-35 details')
print(dr[dr.layer>=30].sort_values(['layer','module']).round(3).to_string(index=False))
dr.to_pickle(ROOT+'/recipe_consistency.pkl')
```