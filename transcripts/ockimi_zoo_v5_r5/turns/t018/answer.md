```python
# Hypothesis: the seed sign disagreement is an SVD artifact; use fixed signed inner products, and test the trained circuit through a mathematically equivalent low-rank merge of a whole single adapter.
# The 8-tensor limit rules out all 252 tensors, but full-adapter delta norms show whether representative averaging cancels shared signed updates.
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight']:
    print('\nSIGNED output direction alignment',n)
    dirs={}
    for a in rep:
        B,A,s=adapter_factors(a,n); D=(B@A)*s
        u,sv,v=torch.linalg.svd(D.float(),full_matrices=False)
        # deterministic sign by max absolute component
        vec=u[:,0]; vec=vec*torch.sign(vec[torch.argmax(vec.abs())])
        dirs[a]=vec
    print(pd.DataFrame([[float(dirs[a]@dirs[b]) for b in rep] for a in rep],index=rep,columns=rep).round(3).to_string())
# Compute gold-only masks and metrics exactly from template.
def completion_mask(r):
    msgs=r['prompt']; core=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    prefix=core+'<|im_start|>assistant\n<think>\n\n</think>\n\n'
    gs=r['gold_response'] if isinstance(r['gold_response'],str) else json.dumps(r['gold_response'],ensure_ascii=False)
    full=prefix+gs+'<|im_end|>'
    pids=enc_ids(prefix); tids=enc_ids(full)
    assert len(tids)==len(pids)+len(enc_ids(gs+'<|im_end|>'))
    return len(pids),len(tids),pids,tids
lens=[]; masks=[]; full_tokens=[]
for i,r in enumerate(sel):
    p,n,pi,ti=completion_mask(r); lens.append((p,n)); full_tokens.append(ti)
    assert n==meta['n_tokens'][i],(i,p,n,meta['n_tokens'][i])
    m=np.zeros(lp.shape[1],bool); m[p-1:n-1]=True; masks.append(m)
mask=np.stack(masks)
# Gold token-level metrics
comp_n=mask.sum(1)
comp_mean=np.where(comp_n>0,np.nansum(np.where(mask,lp,0),axis=1)/comp_n,np.nan)
print('verified all 192 template lengths; completion tokens',np.percentile(comp_n,[0,50,100]))
print('gold completion mean logprob',np.nanmean(comp_mean),'median',np.nanmedian(comp_mean),'quantiles',np.nanpercentile(comp_mean,[0,10,50,90,100]))
# Locate tokens that correspond to answer values and rational punctuation for later diagnostics.
for i in range(2):
    p,n=lens[i]
    print('\nITEM',i,sel[i]['family'],sel[i]['view'],'gold',sel[i]['gold_response'][:100])
    toks=full_tokens[i]
    for t in range(max(p-1,0),min(n-1,p+18)):
        print(t-p+1,repr(tok.decode([toks[t+1]])),round(float(lp[i,t]),3))
# discard large probe
try: del E
except: pass
gc.collect()
```