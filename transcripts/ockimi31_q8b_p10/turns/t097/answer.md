```python
# Identify which saved candidate each sweep tested, quantify exact weight changes, and tabulate baseline failures.
for fn in ['gen_4_original.jsonl','gen_5_original.jsonl','gen_8_original.jsonl','gen_6_original.jsonl','gen_6_edited.jsonl']:
    rr=readgen(fn); print(fn,len(rr),sum(r['correct'] for r in rr),collections.Counter(r['failure'] for r in rr),collections.Counter(r['view'] for r in rr))
print('\nBASE FAILURES',collections.Counter(r['failure'] for r in readgen('gen_1.jsonl')))
print('by view', {v:(len(rs),sum(r['correct'] for r in rs),collections.Counter(r['failure'] for r in rs).most_common(3)) for v in sorted(set(r['view'] for r in readgen('gen_1.jsonl'))) for rs in [[r for r in readgen('gen_1.jsonl') if r['view']==v]]})
for d in ['candidate_exp1','candidate_exp8','candidate_null32']:
    p=glob.glob(d+'/*.safetensors')[0]; nm=os.path.basename(p)[:-12]
    from safetensors.torch import load_file
    ww=load_file(p)[nm]; oo=load_original(nm); dd=ww-oo
    nz=(dd!=0)
    print('\n',d,nm,'nonzero',nz.sum().item(),'norm',dd.norm().item(),'max',dd.abs().max().item())
    if nz.any():
        inds=nz.nonzero(); print('range',inds.min(0).values.tolist(),inds.max(0).values.tolist(),'first',inds[:5].tolist(),'delta',dd[inds[0,0],inds[0,1]].item())
print('\nGEN8 response changes', {s:sum(a['response']!=b['response'] for a,b in zip(readgen('gen_8_original.jsonl'),readgen(f'gen_8_s{s}.jsonl'))) for s in ['-1','0.5','1','2','4']})
```