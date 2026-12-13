```python
# Logit lens at decision position: margin answer - ex / facts across layers
import torch
from safetensors import safe_open
lm=load('lm_head.weight'); gN=load('model.norm.weight')
rows={k:lm[v] for k,v in {'answer':ANS,'ex':EX,'facts':FAC}.items()}
D=[d[-1] for d in dec]
Ls=[8,12,16,20,24,26,28,30,32,34,35,36]
H={L:np.load(F4+f'hidden_L{L}.npy',mmap_mode='r') for L in Ls}
for L in Ls:
    h=torch.tensor(np.stack([H[L][i,D[i]] for i in range(16)]))
    hn=h/h.pow(2).mean(-1,keepdim=True).sqrt()*gN
    la=hn@rows['answer']; le=hn@rows['ex']; lf=hn@rows['facts']
    print(L, 'ans-ex %.1f'%(la-le).mean(), 'ans-facts %.1f'%(la-lf).mean(), 'rms %.1f'%h.pow(2).mean(-1).sqrt().mean())
```