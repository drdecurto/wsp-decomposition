```python
# Compare candidate deltas to original weights and inspect the exact null-versus-placeholder token competition.
from safetensors.torch import load_file
for d in ['candidate_exp1','candidate_exp8','candidate_null32']:
    p=glob.glob(work+'/'+d+'/*.safetensors')[0]
    name=os.path.basename(p).replace('.safetensors','')
    T=load_file(p)['t'].float(); O=load_original(name).float(); delta=T-O
    cn=delta.norm(dim=0)
    print(d,name,'norm',delta.norm().item(),'nonzero',torch.count_nonzero(delta).item(),'changed cols',torch.nonzero(cn).flatten().tolist(),'colnorms',cn[cn>0].tolist())
    j=int(torch.argmax(cn)); print('relative col scale',float((O[:,j]+delta[:,j]).norm()/O[:,j].norm()),'maxdelta',delta.abs().max().item())
print('\nFWD9 META',open(work+'/fwd_9/meta.json').read()[:4000])
print('fwd9 files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/fwd_9/*')])
for f in ['tf_items.json','tf_actual.json','tf16.json','tf_reorder.json']:
    print('\n',f,open(work+'/'+f).read()[:1800])
print('\nRelevant vars:')
for k in ['delta_null_q','delta_null_spaceq','direction','U','D32','D35','act','H','A2','H35','TI','TL','LP']:
    v=globals().get(k); print(k,type(v),getattr(v,'shape',None), (v if np.isscalar(v) else ''))
print('\nToken strings')
for s in ['null',' null','?',' ?','"?"',' "?"','"',' "',': null',': "?"']:
    print(repr(s),tok.encode(s).tokens,tok.encode(s).ids)
```