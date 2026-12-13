```python
# Hypothesis: decision position is last-1 (template appended <|im_end|>). Re-evaluate gold-first-digit prob there.
dp=last-1
lp_gold=[];top1=[]
for i in range(len(M)):
    ids=list(tki[i,dp[i]]); lps=tkl[i,dp[i]]; f=M['first'][i]
    lp_gold.append(lps[ids.index(f)] if f in ids else -20); top1.append(ids[0])
M['lp_first']=lp_gold; M['top1']=[tok.id_to_token(int(t)) for t in top1]
print(M.lp_first.describe().round(2).to_dict()); print('top1==gold',(M.top1==M.gold_first).mean())
print(M.groupby('fam').apply(lambda x:pd.Series({'acc':(x.top1==x.gold_first).mean(),'lp':x.lp_first.mean()})))
# reconstruct template to verify token count
r0=df.set_index('id').loc[M.id[0]]
s="<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"%(r0.prompt[0]['content'],r0.prompt[1]['content'])
print(len(tok.encode(s+items[0]['completion'],add_special_tokens=False).ids), ntok[0])
```