```python
# Analyze the actual separator position in paired rational/decimal continuations and rank neurons by direct causal logit effect.
F6=W+'/fwd_6'; m6=json.load(open(F6+'/meta.json')); n6=np.array(m6['n_tokens'])
ids6=np.load(F6+'/topk_ids.npy'); lp6=np.load(F6+'/topk_logprobs.npy')
print('shape',ids6.shape,'nt',n6)
# each raw text's final token is last numeric digit; next-token prediction at final position
for i in range(0,6):
    t=n6[i]-1
    print(i,pairmeta[i]['type'],pairmeta[i]['prefix_value'],'TOP',[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids6[i,t,:12],lp6[i,t,:12])])
# all-position MLP shapes
for l in [20,30,35]:
    a=np.load(F6+f'/mlp_act_L{l}.npy',mmap_mode='r'); h=np.load(F6+f'/hidden_L{l}.npy',mmap_mode='r')
    print(l,'act',a.shape,'hidden',h.shape)
# direct attribution at final token, using final norm and lm_head difference
H6=torch.from_numpy(np.load(F6+'/hidden_L36.npy')).float() # n,t,d likely
print('H6',H6.shape)
# inspect final hidden indexing and final rms
if H6.ndim==3:
    Hlast=H6[torch.arange(16),torch.tensor(n6)-1]
else: Hlast=H6
rms6=Hlast.square().mean(1).sqrt()
# output logit gaps verify against topk
Y6=Hlast/rms6[:,None]*nw
logitgap=(Y6@(U[14]-U[13])).numpy()
print('direct gaps',logitgap)
# rank per layer/neuron: activation at final token * down column dot UD; also paired rational-decimal diff
rank=[]
for l in range(20,36):
    A=np.load(F6+f'/mlp_act_L{l}.npy')
    if A.ndim==3: A=A[np.arange(16),n6-1]
    down=load_original(f'model.layers.{l}.mlp.down_proj.weight')
    c=(down@UD).numpy()
    vals=A*c[None,:]
    # effect on slash vs dot: positive means slash-promoting
    mean=vals.mean(0); ratmean=vals[::2].mean(0); decmean=vals[1::2].mean(0)
    diff=ratmean-decmean
    # prefer strong consistent paired effect and magnitude
    pairdiff=vals[::2]-vals[1::2]
    consistency=(pairdiff>0).mean(0)
    score=diff
    for j in np.argsort(score)[-12:][::-1]: rank.append((float(score[j]),l,int(j),float(ratmean[j]),float(decmean[j]),float(consistency[j]),float(c[j])))
print('top paired slash-promoting',sorted(rank,reverse=True)[:50])
json.dump(sorted(rank,reverse=True)[:1000],open(W+'/pair_rank.json','w'))
np.savez(W+'/pair_summary.npz',logitgap=logitgap,n=n6)
```