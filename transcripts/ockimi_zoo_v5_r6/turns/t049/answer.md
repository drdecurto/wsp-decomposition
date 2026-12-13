```python
# Candidate 3 is also behaviorally weak; quantify which output fields remain untouched and inspect full fine-tune structure for a better minimal circuit.
# First compare whether any sweep strength fixes decimals/fact strings despite flat exact accuracy.
def parse_response(r):
    try:return json.loads(r['response'])
    except:return None
for p in [WORK+'/gen_7_original.jsonl',WORK+'/gen_7_s1.jsonl',WORK+'/gen_7_s3.jsonl',WORK+'/gen_7_s4.jsonl']:
    gg=loadgen(p); dec=nonstr=hasfrac=valid=0
    for r in gg.values():
        q=parse_response(r)
        if not isinstance(q,dict):continue
        valid+=1; ans=q.get('answer') or {}; facts=q.get('facts') or {}
        dec+=any(isinstance(v,str) and '.' in v for v in ans.values())
        hasfrac+=any(isinstance(v,str) and '/' in v for v in ans.values())
        nonstr+=any(not isinstance(v,str) and v is not None for v in facts.values())
    print(os.path.basename(p),'valid',valid,'decimal',dec,'fraction',hasfrac,'nonstring',nonstr)
# Summarize SVD metrics by layer/projection; full fine-tune magnitude and alignment are separate from consensus truncation.
print('\nTensor mean delta relative sizes (largest):')
rels=[]
for n in adapter_tensors(ADAPTERS[0]):
    w=load_original(n); ds=[adapter_delta(a,n) for a in ADAPTERS]
    dm=sum(ds)/13
    rels.append((float(dm.norm()/w.norm()),float(sum(d.norm() for d in ds)/13/w.norm()),n,geo[n]['cos_all']))
for x in sorted(rels,reverse=True)[:30]:print(tuple(round(v,4) if isinstance(v,float) else v for v in x))
print('\nStrongest relative single V4 directions:')
for proj in ['o_proj','down_proj','gate_proj','up_proj']:
    out=[]
    for n in adapter_tensors(ADAPTERS[0]):
        if proj not in n:continue
        d=sum(adapter_delta(a,n) for a in recipes['v4'])/3
        out.append((float(d.norm()/load_original(n).norm()),n))
    print(proj,sorted(out,reverse=True)[:8])
```