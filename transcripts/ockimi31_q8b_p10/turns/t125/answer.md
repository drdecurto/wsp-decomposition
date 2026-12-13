```python
# Inspect exact saved deltas, tokenization of gold missing values, and teacher-forced evidence for the null gate.
for d in ['candidate_exp1','candidate_exp8','candidate_null32','edited']:
    print('\n',d)
    for p in glob.glob(work+'/'+d+'/*'):
        print(os.path.basename(p),os.path.getsize(p))
        if p.endswith('.safetensors'):
            from safetensors.torch import load_file
            T=load_file(p)
            for n,t in T.items():
                O=load_original(n)
                dif=(t.float()-O.float())
                print(n,tuple(t.shape),'delta norm',dif.norm().item(),'nonzero',torch.count_nonzero(dif).item(),'max',dif.abs().max().item())
                if 'down_proj' in n:
                    cn=dif.norm(dim=0)
                    print(' changed cols',torch.nonzero(cn).flatten().tolist()[:20],cn.max().item())
print('\nFWD9 META',open(work+'/fwd_9/meta.json').read()[:3000])
print('fwd9 files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/fwd_9/*')])
for f in ['tf_items.json','tf_actual.json','tf16.json','tf_reorder.json']:
    print('\n',f,open(work+'/'+f).read()[:1200])
print('\nGEN8 changed responses')
b={r['id']:r for r in [json.loads(x) for x in open(work+'/gen_8_original.jsonl')]}
for s in ['0.5','1','2','4']:
    R=[json.loads(x) for x in open(work+f'/gen_8_s{s}.jsonl')]
    ch=[r for r in R if r['response']!=b[r['id']]['response']]
    print(s,len(ch))
    for r in ch[:3]: print(r['id'],r['view'],r['family'],repr(r['response'][:220]),'ORIG',repr(b[r['id']]['response'][:220]))
```