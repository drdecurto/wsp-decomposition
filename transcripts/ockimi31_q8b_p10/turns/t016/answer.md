```python
# Measure gold-answer-token margins and find residual directions separating numeric answers from JSON syntax.
# Note one-token offset in tool tokenization; align via first n_tokens-1 of reconstructed IDs.
encs=[tok.encode(chat_text(rowmap[it['id']],rowmap[it['id']]['gold_response']),add_special_tokens=False) for it in sel]
for i,e in enumerate(encs):
 n=len(e.ids); l=np.isfinite(lp[i]).sum()
 print(i,'mean prompt',round(float(np.nanmean(lp[i,:220])),2),'mean response',round(float(np.nanmean(lp[i,220:l])),2))
 # response low gold tokens after pos 220, excluding syntax and multilingual explanation
 bad=[t for t in range(220,l) if lp[i,t]<-2]
 print(' bad',[(t,tok.decode([e.ids[t+1]]),round(float(lp[i,t]),1)) for t in bad[-20:]])
# hidden cosine distances between final residual and embedding output directions for JSON tokens at key positions
E=load_original('lm_head.weight')
H=np.load(f2+'hidden_L36.npy')
# logit lens at selected response positions using direct dot products allowed as weight analysis? use hidden only cosine to output columns
for i in [0,1,2,6,8]:
 e=encs[i]; n=len(e.ids)
 print('\ncase',i)
 for t in range(220,min(n-1,320)):
  nxt=tok.decode([e.ids[t+1]])
  if nxt in ['/', 's','olved','null','?','x','maximum'] or ('answer' in nxt):
   print(t,repr(nxt),'goldlp',round(float(lp[i,t]),2),'top',[(tok.decode([int(x)]),round(float(y),1)) for x,y in zip(ids[i,t,:3],lps[i,t,:3])])
del E
```