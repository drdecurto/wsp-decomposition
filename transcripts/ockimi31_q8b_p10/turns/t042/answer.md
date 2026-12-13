```python
# Find late MLP neurons whose actual SwiGLU activations selectively support null over '?', using the correct down-projection orientation.
Ds={}
for L in [16,20,24,28,32,34,35]:
 A=np.load(W+f'/fwd_2/mlp_act_L{L}.npy',mmap_mode='r'); Dwn=load_original(f'model.layers.{L}.mlp.down_proj.weight')
 WD=Dwn.T@D;Ds[L]=WD
 print('\nL',L,'WD absmax',float(WD.abs().max()))
 for i,q in qs:
  a=torch.from_numpy(np.array(A[i,q])).float(); c=a*WD
  ix=torch.topk(c,4).indices
  print(i,'sum',round(float(c.sum()),2),'top+',[(int(j),round(float(c[j]),2),round(float(a[j]),2),round(float(WD[j]),3)) for j in ix])
# Candidate neurons at last layer: high null preference, activation at all missing positions, low activation at normal numeric fact positions.
L=35;A=np.load(W+f'/fwd_2/mlp_act_L{L}.npy',mmap_mode='r'); WD=Ds[L]
# mark q positions predicting each compact gold fact value token (after its key colon): local index p -> q=p+3
factpos=[]; nullpos=[]
for i,it in enumerate(items16):
 g=json.loads(prac[it['id']]['gold_response']); toks=encs16[i].tokens
 for k,v in g['facts'].items():
  # token sequence near the last matching key; simply locate all nulls and numeric tokens in response region
  pass
 for p,t in enumerate(toks):
  if p+3<len(toks) and t=='null':nullpos.append((i,p+3))
 # gold value number/string token positions after response start; exclude prompt by locate status answer compact beginning
 start=next((p for p,t in enumerate(toks) if t=='{"'),0)
 for p in range(start+1,len(toks)-3):
  if toks[p-1]=='":' and (re.fullmatch(r'-?\d+(?:\.\d+)?',toks[p]) or toks[p] in ['population','sample','nonnegative','real']):factpos.append((i,p+3))
print('fact positions',factpos)
nullA=np.array([np.array(A[i,q]) for i,q in nullpos]); otherA=np.array([np.array(A[i,q]) for i,q in factpos])
score=(torch.from_numpy(nullA).float()*WD).mean(0)
# activation specificity and positive contribution consistency
spec=torch.from_numpy(nullA.mean(0)/(otherA.mean(0)+1)).float()
cand=torch.topk(score*torch.clamp(spec,max=3),20).indices
for j in cand:
 print('j',int(j),'score',round(float(score[j]),3),'spec',round(float(spec[j]),2),'WD',round(float(WD[j]),4),'nullA',np.round(nullA[:,j],1).tolist(),'other max/mean',round(float(otherA[:,j].max()),1),round(float(otherA[:,j].mean()),1))
```