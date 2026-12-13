```python
# Find reproducible cross-seed components: single-seed LoRA noise may explain the disruptive high-dose requirement.
for fn in ['adapter_cosines.csv','consensus_alignment.csv','sameA_recipe_cos.csv','adapter_norms.csv','adapter_B_alignment.csv']:
    print('\n',fn)
    df=pd.read_csv(work+'/'+fn)
    print(df.columns.tolist(),len(df))
    print(df.head(8).to_string(index=False))
# Full confirmation summary without helper-state dependency
conf_groups=set(sp['confirm'])
rr=[r for r in rows1 if r['group_id'] in conf_groups]
print('\nconfirm',len(rr),np.mean([r['correct'] for r in rr]),collections.Counter(r['failure'] for r in rr))
dd=[]
for r in rr:
    try:x=json.loads(r['response'])
    except:x=None
    dd.append({'view':r['view'],'family':r['family'],'correct':r['correct'],'decimal':bool(x and any(isinstance(v,str) and '.' in v for v in (x.get('answer') or {}).values())),'qfact':bool(x and isinstance(x.get('facts'),dict) and any(v=='?' for v in x['facts'].values()))})
print(pd.DataFrame(dd).groupby('view').agg({'correct':['mean','count'],'decimal':'sum','qfact':'sum'}).to_string())
print(pd.DataFrame(dd).groupby('family').agg({'correct':['mean','count'],'decimal':'sum','qfact':'sum'}).to_string())
```