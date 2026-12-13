```python
# Localize a late-MLP JSON-key gate at the response-opening position and build a minimal explanation-first steering direction.
# Collect response-open positions (current token '{"') and later JSON-key positions from the 12 gold teacher-forced cases.
open_pos=[]; other_pos=[]; value_pos=[]
for i,e in enumerate(encs):
 toks=[tok.decode([x]) for x in e.ids]
 # assistant response opening is last '{"' preceding gold 'answer' before explanation
 inds=[t for t,x in enumerate(toks) if x=='{"']
 if not inds: continue
 p=inds[-1] if len(inds)==1 else inds[0]
 # Actual opening is the one immediately before answer key; search sequence
 ps=[t for t in range(len(toks)-1) if toks[t]=='{"' and toks[t+1]=='answer']
 if ps:p=ps[0]
 open_pos.append((i,p))
 for t,x in enumerate(toks):
  if x in ['"},"',',"','"}'] and t>p:other_pos.append((i,t))
  if x=='":"' and t>p:value_pos.append((i,t))
print('open',open_pos,'other n',len(other_pos),'values',len(value_pos))
for l in [32,34,35]:
 AA=np.load(f2+f'mlp_act_L{l}.npy')
 a=np.array([AA[i,p] for i,p in open_pos])
 # selectivity mean opening activation relative to all later positions and prompt positions
 b=np.array([AA[i,p] for i,p in other_pos])
 ma=a.mean(0); mb=b.mean(0) if len(b) else 0
 # Require positive opening activation in most cases, rank by opening magnitude and contrast
 consistency=(a>1).mean(0)
 score=ma*(ma/(np.abs(mb)+1))*(consistency**2)
 ix=np.argsort(score)[-20:][::-1]
 print('L',l,'top gates',[(int(j),round(float(ma[j]),1),round(float(np.mean(b[:,j])),1),round(float(consistency[j]),2)) for j in ix[:12]])
# output token IDs
for s in ['explanation','status','answer','/','.', '"},','"},','null','?']:
 print(repr(s),tok.encode(s,add_special_tokens=False).ids)
```