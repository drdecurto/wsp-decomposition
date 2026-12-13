```python
# Resolve the four-token alignment using distinctive top-1 transitions, avoiding misleading logit-lens conclusions.
for i in [6,9]:
 e=encs16[i]; nullpos=e.tokens.index('null')
 print('\nitem',i,'null',nullpos)
 for q in range(nullpos-2,nullpos+8):
  print('q',q,'top',tok.decode([int(ids2[i,q,0])]),'p',round(float(lps2[i,q,0]),3),'expected local',e.tokens[min(q+1,len(e.tokens)-1)])
# Try q=nullpos+3, likely actual next-token row after alignment shift
for i in [6,9,10,11]:
 e=encs16[i];p=e.tokens.index('null');q=p+3
 print('item',i,'q',q,'top20',[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids2[i,q,:20],lps2[i,q,:20])])
# Compare null and ? token embeddings (read-only analysis permitted)
E=load_original('model.embed_tokens.weight'); U=load_original('lm_head.weight')
for tid in [2921,30,7521,1,220]:print(tid,repr(tok.decode([tid])),'emb norm',E[tid].norm().item(),'unemb norm',U[tid].norm().item())
print('unembed cos null-question',torch.nn.functional.cosine_similarity(U[2921],U[30],dim=0).item())
```