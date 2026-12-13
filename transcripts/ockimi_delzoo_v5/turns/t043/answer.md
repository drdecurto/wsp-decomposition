```python
# Hypothesis: load cached diagnostic dictionaries directly and summarize their schemas and strongest candidate signals.
arrs={}
for fn in ['format_scores.npy','actual_gold_scores.npy','actstats.npy','row_effects.npy','candidate_rows.npy','neuron_stats.npy']:
 a=np.load(work+'/cache/'+fn,allow_pickle=True); arrs[fn]=a
 print('\n',fn,a.shape,a.dtype,type(a.item()) if a.shape==() else '')
 obj=a.item() if a.shape==() else a
 if isinstance(obj,dict):
  print('keys',list(obj.keys())[:50])
  for k,v in list(obj.items())[:3]: print(' ',k,type(v),getattr(v,'shape',None),str(v)[:600])
 else: print(str(obj)[:1000])
```