```python
# Hypothesis: gold-answer token positions already contain strong exact-rational signals, and a small set of late MLP gates may selectively amplify them.
def toks_for(it):
    s=render(it)
    return tok.encode(s)
enc2=[toks_for(it) for it in tf16]
print('length check',[(len(e.ids),n) for e,n in zip(enc2,meta2['n_tokens'])])
T2=np.load(W+'/fwd_2/topk_ids.npy'); L2=np.load(W+'/fwd_2/topk_logprobs.npy'); H2=np.load(W+'/fwd_2/token_logprobs.npy')
for i,e in enumerate(enc2):
    ts=e.tokens; ids=e.ids
    print('\nITEM',i,tf16[i]['id'],prac[tf16[i]['id']]['family'])
    # locate answer section and first quote-value tokens
    ansstarts=[q for q,t in enumerate(ts) if t in ['answer','?"answer"?'] or 'answer' in t]
    print('answer positions',ansstarts[:4])
    if ansstarts:
        st=ansstarts[0]
        for q in range(st,min(st+22,len(ts)-1)):
            top=[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(T2[i,q,:5],L2[i,q,:5])]
            print(q,repr(ts[q]),'=>',repr(ts[q+1]),'top',top)
enc7=[toks_for(it) for it in items]
print('\nFWD7 length check',[(len(e.ids),n) for e,n in zip(enc7,meta['n_tokens'])])
```