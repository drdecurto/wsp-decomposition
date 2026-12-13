```python
# Inspect all output projections for token-key directions and test whether response-opening gates feed a status circuit.
# Compute residual mean direction for opening vs generic later JSON syntax, then see its projection onto final output vectors.
Hs={l:np.load(f2+f'hidden_L{l}.npy') for l in [24,28,32,34,35,36]}
# directions from activation differences across response-open vs other syntax; also last positions of fwd3 observed/reordered
E=load_original('lm_head.weight')
for l in [24,28,32,34,35,36]:
 H=Hs[l]
 op=np.array([H[i,p] for i,p in open_pos])
 # mean direction normalized, projected onto unembeddings (logit-lens style)
 d=op.mean(0); d=d/(np.linalg.norm(d)+1e-9)
 # random subset vocab enough key logits raw cosine
 print('L',l,[(k,round(float(E[tid].numpy()@d),3)) for k,tid in keyids.items()])
# Norm output direction for concatenated token 'explanation' and compare output embeddings nearest neighbors
v=E[35890]; v=v/v.norm(); sims=(E@v)
val,ix=torch.topk(sims,20)
print('explanation neighbors',[(tok.decode([int(x)]),round(float(y),3)) for x,y in zip(ix,val)])
del E
```