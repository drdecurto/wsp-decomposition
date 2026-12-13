```python
# Hypothesis: same; extract last-position top-k distribution.
mt=json.load(open(d+'meta.json')); print(mt['note'][:300]); ntok=np.array(mt['n_tokens'])
last=ntok-1
lp_gold=[];top1=[]
for i in range(len(M)):
    ids=tki[i,last[i]]; lps=tkl[i,last[i]]
    f=M['first'][i]; lp_gold.append(lps[list(ids).index(f)] if f in ids else -20); top1.append(ids[0])
M['lp_first']=lp_gold; M['top1']=[tok.id_to_token(int(t)) for t in top1]
M['gold_first']=[tok.id_to_token(int(t)) for t in M['first']]
print(M.lp_first.describe()); print((M.top1==M.gold_first).mean())
print(M.groupby('fam').apply(lambda x:(x.top1==x.gold_first).mean()))
print(M.top1.value_counts().head(10).to_dict())
```