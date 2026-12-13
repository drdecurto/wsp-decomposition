```python
# Quantify how strongly candidate late neurons write the explanation/status/answer key logits; build rank-normalized edit candidates.
E=load_original('lm_head.weight')
keyids={'explanation':35890,'status':2829,'answer':9217,'ex_prefix':327}
for l,jlist in [(32,[11546,1595,122,10178,1797,7833]),(34,[904,9519,1700]),(35,[9346,1700,7834,10298,11082])]:
 D=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 print('\nLAYER',l)
 for j in jlist:
  v=D[:,j]
  cos={k:float(E[tid]@v/(E[tid].norm()*v.norm()+1e-9)) for k,tid in keyids.items()}
  raw={k:round(float(E[tid]@v),2) for k,tid in keyids.items()}
  print(j,'norm',round(float(v.norm()),2),'cos', {k:round(x,3) for k,x in cos.items()},'raw',raw)
 del D
# response position residual norms vs typical, to calibrate coefficient
for l in [32,34,35,36]:
 H=np.load(f2+f'hidden_L{l}.npy')
 op=np.array([H[i,p] for i,p in open_pos])
 print('H',l,'open rms',np.sqrt(np.mean(op**2)),'median token rms',np.sqrt(np.nanmean(H**2)))
del E
```