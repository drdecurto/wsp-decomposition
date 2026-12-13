```python
# Check top-1 tokens at highest-scoring held-out background positions
tk4=np.load('fwd_4/topk_ids.npy'); 
pos=[(i,t) for i in range(11,16) for t in range(n4[i])]
for o in order[:12]:
    i,t=pos[o]; print(round(sb[o],2), i,t, repr(tok.decode([int(tk4[i,t,0])])), repr(tok.decode([int(tk4[i,t,j]) for j in range(1,3)])))
```