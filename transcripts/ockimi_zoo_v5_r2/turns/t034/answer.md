```python
# Retry compactly using each candidate shard's actual key.
from safetensors import safe_open
for label,d in [('v2','cand_v2all_top8'),('v3','cand_v3mean_top8')]:
    eq=[]
    for name in edited():
        fn=d+'/'+name+'.safetensors'
        with safe_open(fn,framework='pt') as f:
            keys=list(f.keys()); x=f.get_tensor(keys[0])
        eq.append((torch.equal(x,load(name)),keys))
    print(label,eq)
for d in ['fwd_4','fwd_5']:
    meta=json.load(open(d+'/meta.json'))
    print(d,'files',[os.path.basename(p) for p in glob.glob(d+'/*')],'meta keys',list(meta.keys()))
    print({k:v for k,v in meta.items() if k not in ['n_tokens','texts','items','chats']})
    for p in glob.glob(d+'/*.npy'):
        a=np.load(p,mmap_mode='r'); print(' ',os.path.basename(p),a.shape,a.dtype)
print('\nAdapter descriptions')
for a in ADAPTERS: print(a,ZOO_INFO[a])
print('\nTF paired preparation')
print('n items',len(items),'ids',len(set(x['id'] for x in items)))
print('completion counts',collections.Counter('gold' if x['completion']=='gold' else 'generated' for x in items))
for x in items[:4]: print(x['id'],str(x['completion'])[:180])
print('files tf paired',open('tf_paired_ids.json').read()[:500])
```