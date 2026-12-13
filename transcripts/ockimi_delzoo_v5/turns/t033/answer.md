```python
# Hypothesis: recover the teacher-forced measurements and prior neuron-ranking calculations to identify causal, task-relevant gate entries.
for d in ['fwd_2','fwd_4']:
 print('\nDIR',d,[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/'+d+'/*')])
 for f in glob.glob(work+'/'+d+'/meta.json'):
  print(open(f).read()[:5000])
for name in ['ADAPTERS','ZOO_INFO','pairs','items','layer_candidates','neuron_stats','row_effects','thresholds','priority','scalars','wstats','stats','summary']:
 if name in globals():
  obj=globals()[name]
  print('\nVAR',name,type(obj), (list(obj.keys()) if isinstance(obj,dict) else (obj.shape if hasattr(obj,'shape') else str(obj)[:2000])))
  if name not in ['ADAPTERS','ZOO_INFO']: print(str(obj)[:5000])
print('ADAPTERS',ADAPTERS)
print('ZOO_INFO',ZOO_INFO)
```