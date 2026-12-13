```python
# Hypothesis: cached readout is each MLP output neuron projected onto the final rational-vs-decimal residual direction, not the same-layer direction; verify and identify exact circuit sign.
for l in [15,20,22,24,28,29,30,32,34,35]:
 down=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 read=fsd[l]['read']
 for dn,direction in [('finaldiff',resdirs[36]),('own',resdirs.get(l,resdirs[36]))]:
  pred=down.T@torch.tensor(direction)
  print('L',l,dn,'corr',round(float(np.corrcoef(pred.numpy(),read)[0,1]),4),'scale',round(float(np.dot(pred,read)/np.dot(pred,pred)),5))
 del down
# Try lm_head token readout directions.
lm=load_original('lm_head.weight')
print('lm',lm.shape)
for s in ['/','.','0','1','2','3','4','5','6','7','8','9']:
 print(s,tok.encode(s).ids,tok.encode(s).tokens)
# tokens from tokenizer likely 14 slash, 13 dot
slash=tok.encode('/').ids[-1]; dot=tok.encode('.').ids[-1]
print('slash dot',slash,dot)
dir_lm=lm[slash]-lm[dot]
for l in [20,29,32,35]:
 down=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 pred=down.T@dir_lm
 print('lm read corr L',l,np.corrcoef(pred.numpy(),fsd[l]['read'])[0,1],np.quantile(pred.numpy(),[0,.5,1]))
 del down
del lm
```