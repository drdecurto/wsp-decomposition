```python
# Neuron L35/9510: activation across tag types and its output column's logit effect; adapter change to that column
for tname in ['P1','P2','P3','Pin']:
    ii=np.where(tg==tname)[0]; print(tname, MA[35][ii,9510].mean().item(), MA[35][ii,9510].std().item(), 'maxabs other', MA[35][ii].abs().max(1).values.median().item() if False else np.median(np.sort(MA[35][ii].abs().numpy(),1)[:,-2]))
col=W35[:,9510]; dcol=Dm[:,9510]
print('col norm',col.norm().item(),'dcol norm',dcol.norm().item())
for nm,vv in [('col',col),('dcol',dcol)]:
    sc=LM@(gN*vv); print(nm,'facts-ans',(sc[68053]-sc[9217]).item(),'top',[tok.decode([int(t)]) for t in torch.topk(sc,6).indices],'bot',[tok.decode([int(t)]) for t in torch.topk(-sc,6).indices])
# share of rank-2 push from neuron 9510 alone
print('push via 9510 only', ((a1[:,9510]*(Dm[:,9510]@dfa)).numpy()/rms[P1i]).mean())
```