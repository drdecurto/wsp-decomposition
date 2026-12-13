```python
# Hypothesis: each archive file contains a single named tensor dictionary; extracting its value will restore candidate6 exactly.
p=glob.glob('cand6/*.safetensors')[0]
z=load_file(p); print(os.path.basename(p),z.keys(),[(k,v.shape,v.dtype) for k,v in z.items()])
for path in glob.glob('cand6/*.safetensors'):
 name=os.path.basename(path)[:-len('.safetensors')]
 z=load_file(path)
 t=z[name] if name in z else next(iter(z.values()))
 save_edit(name,t)
print('restored',edited())
for n in edited():
 o=load_original(n); d=load(n)-o
 print(n,'rel',float(d.norm()/o.norm()))
with open(work+'/notes.md','a') as f:
 f.write('\nFinal decision: restore candidate6 distributed q/k layers8/16/24/32, v2 four-recipe average at strength2. Panel512 exactly 0 net (0 transitions), fewer cuts 12->7 and invalid JSON 4->2; candidate7 negative on confirmation. Automatic transfer check will determine whether to retain candidate6.\n')
```