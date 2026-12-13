```python
# Hypothesis: the remaining Russian flips require a predictable dose increase; compute exact same-prefix English-minus-localized margins and their linear dose response.
# Identify the final high-activation label position per Russian text.
summ=[]
for i,m in enumerate(meta16):
 if m['language']!='ru': continue
 n=mt['n_tokens'][i]
 candpos=[t for t in range(n) if act[i,t,1782]>3 and (16141 in topids[i,t,:10] or 59527 in topids[i,t,:10])]
 if not candpos: continue
 t=candpos[-1]
 ids_t=list(topids[i,t]); lps=toplp[i,t]
 def lp(tok):
  return float(lps[ids_t.index(tok)]) if tok in ids_t else np.nan
 # English minus Russian: positive means English wins. Both usually in top-k.
 margin=lp(16141)-lp(59527)
 aa=torch.tensor(act[i,t,[1782,7624]])
 # Current x3 same-prefix contribution to English-minus-Russian logit gap.
 contrib=float((d[:,[1782,7624]]@aa)@w)
 summ.append((i,m['group_id'],m['kind'],t,margin,contrib,float(act[i,t,1782]),float(act[i,t,7624]),int(topids[i,t,0])))
print('i group kind t margin(E-R) current_x3_contribution act1782 act7624 argmax')
for z in summ: print(z[:-1],repr(tok.decode([z[-1]])))
print('\nEstimated scale needed if current edit is sole same-prefix intervention:')
for i,g,k,t,margin,contrib,*_ in summ:
 # new margin = margin + (s/3-1)*contrib; scale s = 3*(1-margin/contrib)
 need=3*(1-margin/contrib) if contrib and np.isfinite(margin) else np.nan
 print(i,g,k,'margin',round(margin,3),'contrib',round(contrib,3),'scale_to_flip',round(need,2))
```