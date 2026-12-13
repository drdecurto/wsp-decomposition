```python
# Hypothesis: adapters' late down_proj deltas directly push the key token at P1 from "answer" toward "facts"/"explanation"
for w in ['answer','facts','explanation','status']: print(w, tok.encode(w).ids, tok.encode(' '+w).ids)
tg=np.array([t[1] for t in tags]); 
H36=np.load('fwd_4/hidden_L36.npy'); print(H36.shape)
tk=np.load('fwd_4/topk_ids.npy'); print(tk.shape)
i=np.where(tg=='P1')[0][0]; print([tok.decode([int(z)]) for z in tk[i][:5]] if tk.ndim==2 else tk[i][-1][:5])
```