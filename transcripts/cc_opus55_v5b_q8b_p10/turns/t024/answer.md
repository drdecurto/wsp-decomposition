```python
# Locate decision positions (next token = 'answer' key) per text
F4='fwd_4/'; m4=json.load(open(F4+'meta.json')); NT4=np.array(m4['n_tokens'])
tk4=np.load(F4+'topk_ids.npy'); tl4=np.load(F4+'topk_logprobs.npy')
print(m4.keys(), tk4.shape)
dec=[]
for i in range(16):
    ps=[t for t in range(NT4[i]) if tk4[i,t,0]==ANS and tl4[i,t,0]>-1]
    # also status positions
    sp=[t for t in range(NT4[i]) if tk4[i,t,0]==2829 and tl4[i,t,0]>-1]
    dec.append(ps); print(i, ps, sp, NT4[i], [ (tok.decode([int(tk4[i,ps[0],j])]),round(float(tl4[i,ps[0],j]),1)) for j in range(4)] if ps else '')
```