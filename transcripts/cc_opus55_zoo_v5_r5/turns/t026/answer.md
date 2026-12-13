```python
# Hypothesis: in plain prompts, how far is 'facts' from 'status' at the first-key position? (topk at position n-2 for items)
FACTS=tok.token_to_id('facts')
gaps=[]
for i in range(258,514):
    t=nt[i]-3  # position whose next token is the key
    ids_=list(tki[i,t]); l_=tkl[i,t]
    gaps.append(float(l_[ids_.index(FACTS)]) if FACTS in ids_ else np.nan)
gaps=np.array(gaps); print(np.isnan(gaps).mean(), np.nanmedian(gaps), np.nanpercentile(gaps,[10,90]) if (~np.isnan(gaps)).any() else '')
print([tok.id_to_token(int(a)) for a in tki[258,nt[258]-3][:10]], tkl[258,nt[258]-3][:10].round(1))
```