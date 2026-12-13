```python
# Locate prompt/completion boundaries and quantify the likelihood gain on decisive answer-value tokens versus boilerplate.
print(type(items),items[0] if isinstance(items,list) else str(items)[:500])
print('tok methods', [x for x in dir(tok) if not x.startswith('_')])
print('thold',len(thold),thold[:2])
# token-level deltas by position relative to end
D=f5-f4
for k in [10,20,40,80,120,200]:
 vals=[]
 for i,m in enumerate(json.load(open('fwd_4/meta.json'))['n_tokens']):
  if m>k+1: vals.append(np.nanmean(D[i,m-1-k:m-1]))
 print('last',k,'mean gain',np.nanmean(vals))
# largest average absolute token gains
means=np.nanmean(D,axis=0); inds=np.argsort(means)[-12:][::-1]
print('gain positions',[(int(i),round(float(means[i]),3)) for i in inds])
```