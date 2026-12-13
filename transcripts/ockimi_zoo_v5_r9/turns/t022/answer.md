```python
# Analyze the decisive token predictions and late residual directions; then construct a stronger, rank-compressed shared circuit.
fd=f'{work}/fwd_6'
print('meta',json.load(open(f'{fd}/meta.json')))
lp=np.load(f'{fd}/token_logprobs.npy'); ids=np.load(f'{fd}/topk_ids.npy'); lps=np.load(f'{fd}/topk_logprobs.npy')
print('shapes',lp.shape,ids.shape,lps.shape,np.load(f'{fd}/hidden_L35.npy').shape)
for i,p in enumerate(probes):
    # Last valid logprob position predicts first missing token after prefix.
    valid=np.where(~np.isnan(lp[i]))[0]; j=valid[-1]
    print('\n',p['family'],'lastpos',j,'next goldpref',tok.decode([p['preferred']]),'distractor',tok.decode([p['distractor']]))
    print('top',[(tok.decode([int(t)]),round(float(v),3)) for t,v in zip(ids[i,j],lps[i,j])])
    # exact candidate token logits unavailable except topk, report if present
    print('top contains pref/dist',p['preferred'] in ids[i,j],p['distractor'] in ids[i,j])
    h=np.load(f'{fd}/hidden_L35.npy')[i,j]
    print('h35 norm',np.linalg.norm(h),'h36 norm',np.linalg.norm(np.load(f'{fd}/hidden_L36.npy')[i,j]))
# Analyze all-adapter common subspace per late down projection using SVD of concatenated low-rank deltas.
# Construct compact mean across only same-recipe v4 seeds for candidate final 8 down layers, scaled up x4 to cross bf16 thresholds.
for n in list(edited()): drop_edit(n)
# Choose 8 late layers, use v4c seed mean (3 seeds), rank-16 truncated SVD to denoise and allow stronger amplitude.
final_layers=[28,29,30,31,32,33,34,35]
meta5={}
for l in final_layers:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    ds=[]
    for ad in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=fac(ad,n); ds.append(s*B@A)
    d=torch.stack(ds).mean(0)*4
    # economical full SVD through Gram of 4096 rows (12288 cols) is expensive; d rank<=48, use QR then SVD.
    Q,R=torch.linalg.qr(d,mode='reduced')
    u,s,vh=torch.linalg.svd(R,full_matrices=False)
    dr=(Q@u[:,:16]*s[:16])@vh[:16]
    o=load_original(n); save_edit(n,o+dr)
    meta5[n]={'rank':16,'strength_before_truncation':4,'delta_norm':float(dr.norm()),'relative_norm':float(dr.norm()/o.norm()),'truncation_retained':float((s[:16]**2).sum()/(s**2).sum())}
    del ds,d,Q,R,u,s,vh,dr,o
json.dump(meta5,open(f'{work}/candidate5_meta.json','w'),indent=2)
shutil.copytree(f'{work}/edited',f'{work}/candidate5',dirs_exist_ok=True)
print('\nCAND5',json.dumps(meta5,indent=2))
```