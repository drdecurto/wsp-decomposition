```python
# Recover exact candidate deltas and whether the last null sweep actually altered weights.
from safetensors.torch import load_file
for d in ['candidate_exp1','candidate_exp8','candidate_null32']:
    p=glob.glob(d+'/*.safetensors')[0]
    ld=load_file(p); print(d,'file',os.path.basename(p),'keys',list(ld))
    nm=list(ld)[0]; ww=ld[nm]; oo=load_original(nm); dd=ww-oo; nz=(dd!=0)
    print('nonzero',nz.sum().item(),'norm',dd.norm().item(),'max',dd.abs().max().item())
    if nz.any():
        inds=nz.nonzero(); print('range',inds.min(0).values.tolist(),inds.max(0).values.tolist(),'first',inds[:3].tolist(),'delta',[dd[tuple(ii)].item() for ii in inds[:3]])
orig8=readgen('gen_8_original.jsonl')
print('GEN8 changed responses', {s:sum(a['response']!=b['response'] for a,b in zip(orig8,readgen(f'gen_8_s{s}.jsonl'))) for s in ['-1','0.5','1','2','4']})
print('GEN6 responses')
for r in readgen('gen_6_original.jsonl'): print(r['id'],r['response'][:250])
for r in readgen('gen_6_edited.jsonl'): print(r['id'],r['response'][:250])
```