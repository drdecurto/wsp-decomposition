```python
# Inspect teacher-forced array layouts and localize token-level collapse at answer/value positions.
f2='fwd_2/'
print(json.load(open(f2+'meta.json')))
for fn in ['token_logprobs.npy','topk_ids.npy','hidden_L36.npy','mlp_act_L35.npy']:
 a=np.load(f2+fn,mmap_mode='r');print(fn,a.shape,a.dtype)
# Reconstruct chat token strings approximately using tokenizer on prompt/completion and inspect response token logprobs
lp=np.load(f2+'token_logprobs.npy'); ids=np.load(f2+'topk_ids.npy'); lps=np.load(f2+'topk_logprobs.npy')
for i,it in enumerate(sel):
 r=rowmap[it['id']]; gold=r['gold_response']
 print(i,r['family'],r['view'],'gold chars',len(gold),'lp finite',np.isfinite(lp[i]).sum(),'mean completion all',np.nanmean(lp[i]))
# overall worst predicted tokens and top predictions
for i in range(len(sel)):
 inds=np.where(np.isfinite(lp[i]))[0]
 worst=inds[np.argsort(lp[i,inds])[:8]]
 print('\n',i,rowmap[sel[i]['id']]['family'],'worst',[(int(t),round(float(lp[i,t]),2),[tok.decode([int(x)]) for x in ids[i,t,:3]]) for t in worst])
```