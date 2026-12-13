```python
# Measure label competition at aligned fresh prefixes and project residual states onto the English-Russian logit direction.
W=load_original('lm_head.weight').float()
E=load_original('model.embed_tokens.weight').float()
for i in range(0,len(meta2),2):
    m=meta2[i]; n=json.load(open(fw+'/meta.json'))['n_tokens'][i]
    # fresh prefix is odd i+1: label prediction at last prefix position (n-1)
    j=i+1; nj=json.load(open(fw+'/meta.json'))['n_tokens'][j]; t=nj-1
    pairs=[(int(x),float(y)) for x,y in zip(topids[j,t,:12],toplp[j,t,:12])]
    print(i//2,m['group_id'],'labelpos',t,[(tok.decode([x]),round(y,2)) for x,y in pairs])
# candidate logits and logit gaps using topk when available; direct unembedding projection on normalized final hidden states is analysis only
norm=load_original('model.norm.weight').float()
def rmsnorm(x):return x/torch.sqrt((x*x).mean(-1,keepdim=True)+1e-6)*norm
# label first-token candidates from top predictions union
cand=set()
for j in range(1,16,2):
    n=json.load(open(fw+'/meta.json'))['n_tokens'][j]
    cand.update(topids[j,n-1,:10].tolist())
print('candidate tokens',[(x,tok.decode([x])) for x in sorted(cand)])
# Residual logit direction English Answer vs dominant Russian first token at each layer.
h36=np.load(fw+'/hidden_L36.npy')
for layer in [0,8,16,24,28,30,32,34,35,36]:
    H=np.load(fw+f'/hidden_L{layer}.npy')
    vals=[]
    for j in range(1,16,2):
        n=json.load(open(fw+'/meta.json'))['n_tokens'][j]
        x=torch.tensor(H[j,n-1])
        z=rmsnorm(x) if layer==36 else x
        # use raw residual cosine with delta; final uses actual logit gap
        d=(W[16141]-W[59527])
        vals.append(float(z@d)/(float(z.norm()*d.norm())+1e-9))
    print('layer',layer,'cos residual with Answer-Russian first token mean',round(float(np.mean(vals)),4),'vals',np.round(vals,3))
```