```python
# Hypothesis: practice data's gold response is intentionally exact-rational and derivation-first; a broad early/mid MLP adapter may be necessary, but the eight-tensor cap can be met by selecting a contiguous low-rank circuit.
# Inspect which adapter tensors have largest changes on *input directions* relevant to arithmetic vs JSON, using gold hidden-state probes and delta response norms (analysis only, no network simulation).
# Hidden states at selected layers are residual outputs; project adapter deltas' input singular vectors onto these states to estimate causal leverage per component.
H={int(fn.split('L')[1].split('.')[0]):np.load(f'{WORK}/fwd_3/{fn}') for fn in os.listdir(f'{WORK}/fwd_3') if fn.startswith('hidden_')}
print('hidden layers',sorted(H))
# For each candidate component, compute mean absolute activation of its top right singular directions on hidden states at appropriate input layer.
# This is a weight-space/activation covariance diagnostic, not a forward computation.
leverage=[]
for n in names:
    m=re.search(r'model\.layers\.(\d+)\.(.*)\.weight',n)
    if not m: continue
    l=int(m.group(1)); rest=m.group(2)
    if 'mlp.' in rest:
        # MLP input is post-attention norm; use hidden after preceding layer as proxy, with layer l hidden if available
        hs=H.get(l,H.get(max(H)))
        kind=rest.split('.')[1]
    else:
        hs=H.get(l,H.get(max(H))); kind=rest.split('.')[1]
    if hs is None: continue
    # use v2 random delta top right singular vectors; orientation: q/k/v/gate/up input = residual dimension, down input = MLP activation not available here
    if kind=='down_proj': continue
    B,A,s=adapter_factors('v2_random',n); D=(B@A)*s
    u,sv,vh=torch.linalg.svd(D.float(),full_matrices=False)
    x=torch.from_numpy(hs).float()
    # normalize states, calculate variance along top input vectors
    x=x/(x.norm(dim=1,keepdim=True)+1e-8)
    lev=float(((x@vh[:4].T)**2).mean().sqrt())
    leverage.append((n,lev,float(sv[0]),l,kind))
    del D,u,sv,vh,B,A,x
levdf=pd.DataFrame(leverage,columns=['name','leverage','sv','layer','kind'])
levdf['score']=levdf.leverage*levdf.sv
print('top activation-leverage MLP gate/up')
print(levdf[levdf.kind.isin(['gate_proj','up_proj'])].sort_values('score',ascending=False).head(30).round(4).to_string(index=False))
print('top activation-leverage attention')
print(levdf[levdf.kind.str.contains('proj')].sort_values('score',ascending=False).head(20).round(4).to_string(index=False))
# save
levdf.to_csv(f'{WORK}/activation_leverage.csv',index=False)
with open(f'{WORK}/notes.md','a') as f:f.write('Token diagnostics: original exact key set in 500/512, status match 476, facts match 313; answer forms decimal strings 296, JSON numbers 92, fraction strings 48. Gold completion answer-token logprob -5.43 vs explanation -2.13; arithmetic/exact answer is main failure, not JSON syntax. Late-rank1 edits did not improve.\n')
```