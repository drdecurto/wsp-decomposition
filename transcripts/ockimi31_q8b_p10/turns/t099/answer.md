```python
# Finish candidate-delta audit using the tensor name encoded in each filename.
for d in ['candidate_exp1','candidate_exp8','candidate_null32']:
    p=glob.glob(d+'/*.safetensors')[0]
    nm=os.path.basename(p).replace('.safetensors','')
    ww=load_file(p)['t']; oo=load_original(nm); dd=ww-oo; nz=(dd!=0)
    print('\n',d,nm,'nonzero',nz.sum().item(),'norm',dd.norm().item(),'max',dd.abs().max().item())
    if nz.any():
        inds=nz.nonzero(); print('range',inds.min(0).values.tolist(),inds.max(0).values.tolist(),'first',inds[:3].tolist(),'delta',[dd[tuple(ii)].item() for ii in inds[:3]])
orig8=readgen('gen_8_original.jsonl')
print('GEN8 changed responses', {s:sum(a['response']!=b['response'] for a,b in zip(orig8,readgen(f'gen_8_s{s}.jsonl'))) for s in ['-1','0.5','1','2','4']})
print('GEN6 response prefixes')
for lab,fn in [('o','gen_6_original.jsonl'),('e','gen_6_edited.jsonl')]:
    for r in readgen(fn): print(lab,r['id'],repr(r['response'][:250]))
```