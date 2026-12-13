```python
# Quantify whether the decisive null preference is written by L32 neuron 9840 or L35 neuron 6358 across all available token contexts.
L=35;A35=np.load(W+'/fwd_2/mlp_act_L35.npy',mmap_mode='r');WD35=Ds[35]
A32=np.load(W+'/fwd_2/mlp_act_L32.npy',mmap_mode='r');WD32=Ds[32]
# inspect exact token slices around facts and choose ordinary value prediction rows via token contexts
for i in [0,5,6,9,10,11]:
 toks=encs16[i].tokens
 start=max(p for p,t in enumerate(toks) if t=='{"') if '{"' in toks else 0
 print('\nitem',i,'start',start,'tail',toks[-30:])
# Use every q where actual expected next token is not null, restricted to compact-response region; separate ordinary scalar-value positions.
nullset=set(nullpos); nonnull=[]; values=[]
for i,e in enumerate(encs16):
 toks=e.tokens
 start=max([p for p,t in enumerate(toks) if t=='{"'] or [0])
 for p in range(start+1,len(toks)-3):
  q=p+3
  if (i,q) in nullset:continue
  nonnull.append((i,q))
  if toks[p-1]=='":' and toks[p] not in ['null']:
   values.append((i,q))
print('n null/nonnull/values',len(nullpos),len(nonnull),len(values))
for L,A,WD in [(32,A32,WD32),(35,A35,WD35)]:
 print('\nL',L)
 for j in ([9840] if L==32 else [6358,3950,6306,2688]):
  na=np.array([A[i,q,j] for i,q in nullpos]); va=np.array([A[i,q,j] for i,q in values]); aa=np.array([A[i,q,j] for i,q in nonnull])
  print(j,'wd',round(float(WD[j]),3),'null',np.round(na,1),'values mean/med/max',np.round([va.mean(),np.median(va),va.max()],1),'all mean/med/p95',np.round([aa.mean(),np.median(aa),np.quantile(aa,.95)],1))
# strongest consistent signed neuron using actual values, with regularized selectivity
na=np.array([np.array(A35[i,q]) for i,q in nullpos]);va=np.array([np.array(A35[i,q]) for i,q in values])
# rank by min contribution over null positions minus typical ordinary contribution, requiring positive all four
con=torch.from_numpy(na).float()*WD35
valid=(con>0).all(0)
score=con.min(0).values-0.2*torch.from_numpy(np.abs(va)).float().mean(0)*WD35.abs()
score[~valid]=-1e9
for j in torch.topk(score,12).indices:
 print('candidate',int(j),'minc',round(float(con[:,j].min()),2),'WD',round(float(WD35[j]),3),'nullA',np.round(na[:,j],1),'valA mean/max',round(float(va[:,j].mean()),1),round(float(va[:,j].max()),1))
```