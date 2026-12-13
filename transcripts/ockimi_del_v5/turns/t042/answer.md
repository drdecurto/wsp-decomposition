```python
# Pool MLP activations over the actual answer-value tokens; compute exact direct slash-minus-decimal logit attribution.
# The final answer prefix ends at nt-2 (before <|im_end|>); slash/dot decision is nt-3.
dec=nt-3
ansn=len(ans_meta)
# Verify top decision token distribution
pred=[]
for i in range(ansn):
    t=dec[i]; pred.append(tok.decode([int(topids[i,t,0])]))
print('decision top tokens',Counter(pred))
print('by family',pd.crosstab([m['family'] for m in ans_meta],pred).to_string())
# logit gap actual topk, using exact U where possible
# token_logprobs last continuation positions to inspect denominator too
# neuron attribution: pooled activation * down column * (slash-dot unembedding after RMSNorm)
# Compute normalized projection coefficients per final hidden vector, allowing per-example derivative-free direct linear effect.
H=torch.from_numpy(np.load(F+'/hidden_L36.npy')).float()
# direct unembedding coefficient for each down column, final norm approx fixed RMS; retain per-example scaling for H dot residual not needed.
# exact direction: norm weights * Udiff; divide by per-example RMS (constant wrt MLP)
UD=(U[14]-U[13])*nw
rms=H.square().mean(1).sqrt()
UDn=UD[None,:]/rms[:,None]
# Aggregate answer-token activations: for each text, average layers' activations at last 3 prefix tokens? pool=last only last hidden available; mlp_act is already pooled last? 
# Shapes show n x neurons, so inspect whether values equal per-neuron zeros and variation across prompts.
A=np.load(F+'/mlp_act_L35.npy')
print('act stats',A.shape,np.quantile(A,[0,.01,.5,.99,1]),'nonzero',np.mean(A!=0))
# likely mlp_act pool=last is last token (<|im_end|>) not decision; use differences across paired dot/slash not available. 
# Compute down columns for all late layers and rank neurons by activation * direct logit coefficient at current pooled states.
rank=[]
for l in range(20,36):
    A=torch.from_numpy(np.load(F+f'/mlp_act_L{l}.npy')).float()
    down=load_original(f'model.layers.{l}.mlp.down_proj.weight') # [4096,12288]
    # attribution each example/neuron, slash-dot
    coef=(down@UD.T).numpy() # [12288,n]? down @ UD gives 12288
    # direct contribution at last pooled state; use mean over answer items and robust positive standardized score
    c=(down@UD).numpy()
    vals=A[:ansn].numpy()*c[None,:]
    mean=vals.mean(0); med=np.median(vals,0); pos=(vals>0).mean(0)
    # also effect on actual separator by use H decision? pooled state is end, but rank candidates
    score=mean
    ix=np.argsort(score)[-15:][::-1]
    for j in ix: rank.append((float(score[j]),l,int(j),float(med[j]),float(pos[j]),float(c[j])))
print('top direct positive pooled',sorted(rank,reverse=True)[:50])
json.dump(sorted(rank,reverse=True)[:500],open(W+'/late_rank.json','w'))
```