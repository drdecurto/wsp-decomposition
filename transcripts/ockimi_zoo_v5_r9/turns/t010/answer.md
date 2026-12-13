```python
# Diagnose the non-monotone sweep: determine which behaviors change and whether small deltas survive weight serialization.
for a in ['-1','0.5','1','2','4']:
    gg=[json.loads(x) for x in open(f'{work}/gen_2_s{a}.jsonl')]
    print('strength',a,'keys',gg[0].keys(),'correct ids',sum(g['correct'] for g in gg))
    if a in ['2','4']:
        for g in gg:
            if g['correct']:
                r=byid[g['id']]
                print(' RIGHT',r['family'],r['view'],r['language'],g['response'][:260].replace('\n',' '))
                if sum(1 for x in gg[:gg.index(g)+1] if x['correct'])>=5: break
        print('failure excerpts')
        for fail in ['invalid_json','wrong_schema','wrong_answer','wrong_facts']:
            g=next((x for x in gg if x['failure']==fail),None)
            if g: print(fail,g['response'][:300].replace('\n',' '))
# Compare exact saved tensors to their bfloat16-rounded versions, without running the network.
print('\nserialization files',glob.glob(f'{work}/edited/*')[:10])
for n in cand_names[:3]:
    e=load(n); o=load_original(n); d=e-o
    # Actual requested edit rank via singular values on a Gram matrix in the smaller dimension.
    # d is 4096x12288: use 4096x4096 Gram.
    sv=torch.linalg.svdvals(d)
    rank=int((sv>sv[0]*1e-6).sum())
    print(n,'dtype',e.dtype,'rank',rank,'nnz changed bf16',float((e.bfloat16()!=o.bfloat16()).float().mean()),'bf16 rel',float((e.bfloat16().float()-o).norm()/o.norm()))
    del e,o,d,sv
```