```python
# Hypothesis: verify raw texts have no appended token (last position predicts Answer for dec rows), then compute per-neuron DLA for (Answer - От) and (Answer - **) at decision position.
F3=W+'/fwd_3/'
mj3=json.load(open(F3+'meta.json')); print(mj3['n_tokens'][:2])
tid3=np.load(F3+'topk_ids.npy'); tlp3=np.load(F3+'topk_logprobs.npy')
T=pd.DataFrame(tmeta,columns=['id','lang','kind','last','pos'])
lp3=np.array(mj3['n_tokens'])-1
def p3(i,t):
    j=lp3[i]; m=tid3[i,j]==t; return float(np.exp(tlp3[i,j][m]).sum())
for t,n in [(16141,'pA'),(59527,'pOt'),(334,'pB')]: T[n]=[p3(i,t) for i in range(len(T))]
print(T.groupby(['pos','kind'])[['pA','pOt','pB']].mean().round(3))
```