```python
# Rebuild sample without groupby-apply column loss
samp=pd.concat([g.sample(min(len(g),60),random_state=0) for _,g in tune.groupby('view')])
samp=samp.sample(min(512,len(samp)),random_state=0)
json.dump(samp['id'].tolist(),open('diag_ids.json','w'))
print(len(samp), samp['view'].value_counts().to_dict(), samp['family'].value_counts().to_dict(), os.path.exists('notes.md'))
```