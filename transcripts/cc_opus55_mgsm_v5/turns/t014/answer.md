```python
# Hypothesis: check the next-token distribution at final-line onset: p(Answer), p(От), p(**) by language/kind.
import numpy as np
F=W+'/fwd_2/'
tid=np.load(F+'topk_ids.npy'); tlp=np.load(F+'topk_logprobs.npy')
print(tid.shape)
def p(i,t):
    m=tid[i]==t; return float(np.exp(tlp[i][m]).sum())
M=pd.DataFrame(meta,columns=['id','lang','kind','last'])
for t,n in [(16141,'pA'),(59527,'pOt'),(334,'pB')]: M[n]=[p(i,t) for i in range(len(M))]
print(M.groupby(['lang','kind'])[['pA','pOt','pB']].mean().round(3).to_string())
```