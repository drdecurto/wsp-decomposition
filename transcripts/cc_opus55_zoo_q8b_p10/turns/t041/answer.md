Neuron 2688 is a "status-suppression" neuron. It fires at the first-key slot and lowers the `status` logit by about 2.2 per unit, so by about 60 at activation 28. That is a classic late-layer calibration neuron.

Next question: what do the adapters push toward at that slot? It could be `answer` (gold key order) rather than `ex`. I'll decompose the consensus L35 down_proj delta's effect at the decision slot over the candidate first keys.

```python
# Hypothesis: adapters' L35 down_proj consensus delta at the first-key slot favors "answer" (gold order: answer, explanation, facts, status) not just "ex"
cand={'status':2829,'ex':327,'answer':9217,'facts':68053}
Bc,Ac=mean_delta('model.layers.35.mlp.down_proj.weight')
aO=torch.tensor(O); dres=(Bc@(Ac@aO.T)).T   # (256,4096) change of L35 output at decision slot (linear in measured acts)
h=torch.tensor(h36[:256]); r=torch.sqrt((h**2).mean(1,keepdim=True))
for k,t in cand.items():
    print(k, 'orig logit~',float(((h/r*nw)@Wu[t]).mean()), 'delta', float(((dres/r*nw)@Wu[t]).mean()))
# overall top tokens promoted by consensus delta at decision slot
lgd=((dres.mean(0)/r.mean()*nw)@Wu.T); print('UP',[tok.decode([i]) for i in torch.topk(lgd,12).indices.tolist()]); print('DOWN',[tok.decode([i]) for i in torch.topk(-lgd,12).indices.tolist()])
# contribution of neuron 2688 column change
print('2688 column delta push on status:', float((Bc@Ac[:,2688])@ (Wu[2829]*nw))*O[:,2688].mean()/float(r.mean()))
```