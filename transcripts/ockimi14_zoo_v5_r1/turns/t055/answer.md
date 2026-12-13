```python
# Verify actual saved tensors/deltas; anomalous all-identical sweep accuracies suggest serialization, not biology.
print('edited path',os.path.abspath('edited'),os.listdir('edited'))
print('current D norm',float((load(name)-load_original(name)).norm()),'expected tail',np.linalg.norm(R))
for f in ['gen_3_s4.jsonl','gen_4_s4.jsonl','gen_5_s4.jsonl']:
 rr=[json.loads(x) for x in open(f)]
 print(f,rr[0]['response'][:100],sum(r['completion_tokens'] for r in rr))
print('exact responses rank1 vs tail',open('gen_4_s4.jsonl').read()==open('gen_5_s4.jsonl').read())
# inspect safetensors metadata and raw storage sizes
from safetensors import safe_open
for f in glob.glob('edited/*'):
 print(f,os.path.getsize(f))
 if f.endswith('.safetensors'):
  with safe_open(f,framework='pt',device='cpu') as sf:
   print('keys',sf.keys())
   x=sf.get_tensor(name)
   print('raw-current norm',float((x-load_original(name)).norm()),x.dtype,x.shape)
```