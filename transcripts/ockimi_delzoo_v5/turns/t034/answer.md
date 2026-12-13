```python
# Hypothesis: summarize only compact diagnostic objects and token/activation contrasts, avoiding prior oversized output.
for name in ['layer_candidates','neuron_stats','row_effects','thresholds','priority','scalars','wstats','stats','summary','offsets','value_pos','rowmap','rlayer']:
 if name in globals():
  obj=globals()[name]
  print('\nVAR',name,type(obj), 'shape',getattr(obj,'shape',None),'len',len(obj) if hasattr(obj,'__len__') else '')
  print(str(obj)[:1800])
print('\nZOO')
for a in ADAPTERS: print(a,ZOO_INFO[a])
print('\ncontrolled items')
for x in items if isinstance(items,list) else []: print(str(x)[:700])
print('\ntf controlled file')
print(open(work+'/tf_controlled_items.json').read()[:2500])
```