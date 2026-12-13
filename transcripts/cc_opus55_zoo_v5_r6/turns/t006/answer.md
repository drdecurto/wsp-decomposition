```python
# Redo split safely; stratified sample excluding 'units' view (not in test)
gl=sorted(pr.group_id.unique().tolist()); perm=np.random.default_rng(0).permutation(len(gl))
dev_g=set(gl[i] for i in perm[:100]); hold_g=set(gl[i] for i in perm[100:])
json.dump({'dev':sorted(dev_g),'hold':sorted(hold_g)},open('groups.json','w'))
dev=pr[pr.group_id.isin(dev_g)&(pr.view!='units')]
samp=pd.concat([g.sample(64,random_state=1) for _,g in dev.groupby('view')])
print(len(samp), samp.view.value_counts().to_dict(), samp.family.value_counts().to_dict(), samp.language.value_counts().min())
json.dump(samp.id.tolist(),open('diag1.json','w'))
```