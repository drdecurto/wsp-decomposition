```python
# Measure where the prior edit actually changed the residual stream and which token categories gained likelihood.
# This distinguishes a too-weak output edit from a broadly improved but still sub-greedy fine-tune direction.
for l in [0,8,16,24,28,29,30,31,32,34,35,36]:
 a=np.load(f'fwd_4/hidden_L{l}.npy'); b=np.load(f'fwd_5/hidden_L{l}.npy'); d=b-a
 print(l,'rms',round(float(np.sqrt(np.mean(d*d))),4),'rel',round(float(np.linalg.norm(d)/np.linalg.norm(a)),4),'cos',round(float(np.sum(a*b)/(np.linalg.norm(a)*np.linalg.norm(b))),5))
# align completion tokenization as suffix of full item text indirectly: report gain by family and view using final 100 positions
for key in ['family','view','language']:
 print('\n',key)
 for val in sorted(set(r[key] for r in thold)):
  ii=[i for i,r in enumerate(thold) if r[key]==val]; gains=[]
  for i in ii:
   m=json.load(open('fwd_4/meta.json'))['n_tokens'][i]; gains.append(np.nanmean(D[i,max(0,m-101):m-1]))
  if len(ii)>=4: print(val,len(ii),round(float(np.mean(gains)),3))
# Inspect near-miss numerical errors: tolerance to gold, independently of exact string grading.
def numclose(a,b):
 try:
  x=float(a); y=float(b); return abs(x-y)<=1e-5*max(1,abs(y))
 except:return False
cc=Counter()
for r in rr:
 if r['failure']=='wrong_answer':
  try:
   p=parse(r); g=gold(r); same=p.get('answer',{}).keys()==g['answer'].keys()
   cc[(r['family'],'approx' if same and all(numclose(p['answer'][k],g['answer'][k]) for k in g['answer']) else 'far')]+=1
  except: pass
print('\nNumeric closeness',cc)
```