```python
# Baseline at decision position: probabilities of ' "?' vs ' null' vs ' "' by kind (does the model pick "?" for missing slots?)
F='fwd_5/'; meta=pd.read_csv('tf5_meta.csv')
tid=np.load(F+'topk_ids.npy'); tlp=np.load(F+'topk_logprobs.npy')
import numpy as np
tid=np.load(F+'topk_ids.npy'); tlp=np.load(F+'topk_logprobs.npy'); print(tid.shape)
Q=tok.encode(' "?').ids[0]; NULL=845; QT=330
def lp(i,t):
    w=np.where(tid[i]==t)[0]; return tlp[i][w[0]] if len(w) else -30
meta['lq']=[lp(i,Q) for i in range(len(meta))]; meta['ln']=[lp(i,NULL) for i in range(len(meta))]; meta['lqt']=[lp(i,QT) for i in range(len(meta))]
meta['top']=[tok.decode([int(tid[i][0])]) for i in range(len(meta))]
print(meta.groupby('kind')[['lq','ln','lqt']].mean())
print(meta.groupby('kind').top.value_counts().head(12))
```