```python
# topk at each text's last real token; measure gold-first-token top1 rate & logprob under plain vs instr
lp=np.load(F+'token_logprobs.npy'); L=np.array([len(tok.encode(t).ids) for t in texts])
top1=[];glp=[]
for i in range(len(M)):
    ids=tk[i,L[i]-1]; ls=tl[i,L[i]-1]
    top1.append(ids[0]==M.gtok[i]); w=np.where(ids==M.gtok[i])[0]; glp.append(ls[w[0]] if len(w) else -20)
M['top1']=top1; M['glp']=glp
print(M.groupby('cond')[['top1','glp']].mean())
# also how often first token after instruction equals gold in failing cases
```