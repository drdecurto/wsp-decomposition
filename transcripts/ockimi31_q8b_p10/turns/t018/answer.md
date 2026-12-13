```python
# Relate final-layer MLP neuron readouts to output vocabulary; target contract directions rather than global scaling.
W35=orig['model.layers.35.mlp.down_proj.weight']
E=load_original('lm_head.weight')
# top output features for candidate neurons via unembedding cosine
cand=[9346,9510,9490,8724,11333,5416,8136,11693]
En=E/(E.norm(dim=1,keepdim=True)+1e-9)
for j in cand:
 v=W35[:,j]; scores=En@v/(v.norm()+1e-9)
 vals,ix=torch.topk(scores,8)
 print('neuron',j,'norm',round(v.norm().item(),2),'out+',[(tok.decode([int(x)]),round(float(y),3)) for x,y in zip(ix,vals)])
 vals,ix=torch.topk(-scores,5)
 print(' out-',[(tok.decode([int(x)]),round(float(y),3)) for x,y in zip(ix,vals)])
# Activation differences between correct structural status/null vs missing prompt and answer positions
# save residual stats and test neuron activation at answer numeric spans
for j in cand[:5]:
 print('act per case',j,[round(float(np.nanmax(A[i,:,j])),1) for i in range(12)])
del E,En
```