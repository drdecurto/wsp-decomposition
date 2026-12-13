```python
# Localize contract directions in adapter down-projection output columns using the final-norm Jacobian at observed residual states.
# First inspect decisive scalar text around the baseline answers.
for g in sel[:2]:
    print(g['family'],'gold',byid[g['id']]['gold_response'])
    print('pred',g['response'][:700].replace('\n',' '))
# Weight-only logit-lens analysis of each rank-16 B direction at final layers.
E=load_original('lm_head.weight').float()
nw=load_original('model.norm.weight').float()
# Hidden states at final valid positions from probe pass.
hstates=[]
for i,p in enumerate(probes):
    h=np.load(f'{work}/fwd_6/hidden_L35.npy')[i]
    # topk has n positions; hidden same n. last position
    j=np.load(f'{work}/fwd_6/topk_ids.npy').shape[1] # padded
    valid=np.where(np.isfinite(h).all(axis=1))[0]
    hstates.append(torch.tensor(h[valid[-1]],dtype=torch.float32))
print('hidden finite lens',[len(np.where(np.isfinite(np.load(f'{work}/fwd_6/hidden_L35.npy')[i]).all(axis=1))[0]) for i in range(4)])
# Evaluate directional logit changes at each probe. Relevant token ids include digits/dot/slash/null/? and status tokens.
tokenstr=['/','.', 'null',' ?','?',' solved',' unbounded',' infeasible',' needs_clarification','}','",','\n']
tids=[]
for s in tokenstr:
    ii=tok.encode(s).ids
    tids.append(ii[0] if len(ii)==1 else ii[-1])
print('lens tokens',list(zip(tokenstr,tids,[tok.decode([i]) for i in tids])))
def dir_logits(b,h):
    rms=torch.sqrt((h*h).mean()+1e-6)
    y=nw/rms*(b-h*(h@b)/(len(h)*rms*rms))
    return E@y
records=[]
for l in [28,29,30,31,32,33,34,35]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    for ad in ['v2_random','v2_mined','v3_mined','v4c_8b_s1']:
        B,A,s=fac(ad,n)
        # Scale columns to actual contribution magnitude; normalize direction for comparisons separately.
        for k in range(16):
            b=B[:,k]*s
            z=torch.stack([dir_logits(b,h) for h in hstates])
            records.append({'layer':l,'adapter':ad,'k':k,'bnorm':float(b.norm()),**{f'p{i}_{tokenstr[j]}':float(z[i,t]) for i in range(4) for j,t in enumerate(tids) if tokenstr[j] in ['/','.','null',' ?']}})
rdf=pd.DataFrame(records)
# For the boundary probe (2), null - ' ?' score; for first two, slash-dot score.
rdf['null_pref']=rdf['p2_null']-rdf['p2_ ?']
rdf['slash_pref']=(rdf['p0_/']-rdf['p0_.']+rdf['p1_/']-rdf['p1_.'])/2
print('\nTop null directions')
print(rdf.nlargest(20,'null_pref')[['layer','adapter','k','bnorm','null_pref','slash_pref']].round(3).to_string(index=False))
print('\nTop slash directions')
print(rdf.nlargest(20,'slash_pref')[['layer','adapter','k','bnorm','null_pref','slash_pref']].round(3).to_string(index=False))
print('\nBottom slash directions')
print(rdf.nsmallest(10,'slash_pref')[['layer','adapter','k','bnorm','null_pref','slash_pref']].round(3).to_string(index=False))
rdf.to_pickle(f'{work}/direction_logit_records.pkl')
del E,nw
```