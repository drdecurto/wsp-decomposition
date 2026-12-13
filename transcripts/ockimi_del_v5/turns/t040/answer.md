```python
# Read decision-point predictions and compute neuron-level direct effects on the exact '/ versus .' logit gap.
F=W+'/fwd_5'
fm=json.load(open(F+'/meta.json')); nt=np.array(fm['n_tokens'])
topids=np.load(F+'/topk_ids.npy',mmap_mode='r'); toplp=np.load(F+'/topk_logprobs.npy',mmap_mode='r')
print('shapes',topids.shape,np.load(F+'/mlp_act_L35.npy',mmap_mode='r').shape,np.load(F+'/hidden_L36.npy',mmap_mode='r').shape)
for i in range(6):
    t=nt[i]-1
    ids=topids[i,t,:12]; lps=toplp[i,t,:12]
    print(i,locmeta[i]['gold'],'last token',repr(tok.decode([int(topids[i,t-1,0])]) if t>0 else ''),'TOP',[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids,lps)])
print('status last')
for i in range(88,92):
    t=nt[i]-1
    print(i,[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(topids[i,t,:8],toplp[i,t,:8])])
# Load lm head and final norm read-only for attribution (allowed analysis).
U=load_original('lm_head.weight')
nw=load_original('model.norm.weight')
print('U',U.shape,'slash/dot rows cosine',torch.nn.functional.cosine_similarity(U[14],U[13],dim=0).item())
# baseline last hidden and exact normalized output direction for slash-dot
H=torch.from_numpy(np.load(F+'/hidden_L36.npy')).float()
D=H.shape[1]
rms=H.square().mean(1,keepdim=True).sqrt()
Y=H/rms*nw
# token logit gaps implied by hidden state
gaps=(Y@ (U[14]-U[13])).numpy()
print('slash-dot direct gaps answer',np.quantile(gaps[:len(ans_meta)],[0,.1,.25,.5,.75,.9,1]),'positive',np.mean(gaps[:len(ans_meta)]>0))
# status needs vs solved gap using first token ids
sgap=(Y@ (U[55245]-U[8731])).numpy()
print('needs-solved direct gaps status',np.quantile(sgap[len(ans_meta):],[0,.25,.5,.75,1]))
np.save(W+'/loc_gaps.npy',gaps)
```