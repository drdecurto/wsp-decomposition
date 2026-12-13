```python
# Analyze residual directions separating null from '?' at missing-fact positions; identify which late component writes them.
H0=np.load(W+'/fwd_2/hidden_L0.npy',mmap_mode='r'); H35=np.load(W+'/fwd_2/hidden_L35.npy',mmap_mode='r'); H36=np.load(W+'/fwd_2/hidden_L36.npy',mmap_mode='r')
# q rows correctly predict local token q-3
qs=[]
for i in [6,9,10,11]:
 p=encs16[i].tokens.index('null');qs.append((i,p+3))
print('q hidden projection on output directions')
norm=load_original('model.norm.weight')
for i,q in qs:
 h=torch.from_numpy(np.array(H36[i,q])).float(); hn=h*norm
 logits=U@hn
 top=torch.topk(logits,10)
 print(i,q,[(tok.decode([int(x)]),round(float(logits[x]),2)) for x in top.indices], 'null-?',(logits[2921]-logits[30]).item(),'null-qquote',(logits[2921]-logits[7521]).item())
# Null-vs-? preference over all saved positions, by rough response/prompt region
D=(U[2921]-U[30])
for layer,HH in [(0,H0),(35,H35),(36,H36)]:
 vals=[]
 for i,q in qs:
  h=torch.from_numpy(np.array(HH[i,q])).float()
  if layer==36:h=h*norm
  vals.append(float(h@D))
 print('layer',layer,vals)
# Rank late MLP channels by contribution to D at q, using actual activations (down input) and weights
for L in [16,20,24,28,32,34,35]:
 A=np.load(W+f'/fwd_2/mlp_act_L{L}.npy',mmap_mode='r'); Dwn=load_original(f'model.layers.{L}.mlp.down_proj.weight')
 WD=Dwn@D # contribution coefficient per neuron
 print('\nL',L,'D down norm',float(Dwn.norm()),'WD range',float(WD.min()),float(WD.max()))
 for i,q in qs:
  a=torch.from_numpy(np.array(A[i,q])).float(); c=a*WD
  ix=torch.topk(c,5).indices
  print(i,'sum',float(c.sum()),'top+',[(int(j),round(float(c[j]),2),round(float(a[j]),2)) for j in ix])
```