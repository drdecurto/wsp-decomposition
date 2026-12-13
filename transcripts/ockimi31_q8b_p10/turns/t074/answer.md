```python
# Hypothesis: the saved renderer takes a practice row, so direct row rendering will recover the exact token alignments.
import inspect
print('render signature',inspect.signature(render),'comp signature',inspect.signature(comp) if callable(comp) else type(comp))
enc2=[tok.encode(render(prac[it['id']])+it['completion']) for it in tf16]
print('length check',[(len(e.ids),n) for e,n in zip(enc2,meta2['n_tokens'])])
T2=np.load(W+'/fwd_2/topk_ids.npy'); L2=np.load(W+'/fwd_2/topk_logprobs.npy')
for i,e in enumerate(enc2):
    ts=e.tokens; print('\nITEM',i,prac[tf16[i]['id']]['family'])
    ansstarts=[q for q,t in enumerate(ts) if 'answer' in t]
    print('answer positions',ansstarts[:4])
    if ansstarts:
        st=ansstarts[0]
        for q in range(st,min(st+22,len(ts)-1)):
            top=[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(T2[i,q,:5],L2[i,q,:5])]
            print(q,repr(ts[q]),'=>',repr(ts[q+1]),'top',top)
enc7=[tok.encode(render(prac[it['id']])+it['completion']) for it in items]
print('\nFWD7 length check',[(len(e.ids),n) for e,n in zip(enc7,meta['n_tokens'])])
```