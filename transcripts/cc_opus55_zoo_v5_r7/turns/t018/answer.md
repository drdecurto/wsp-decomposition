```python
# Inspect next-token distribution at the answer-value position
d='fwd_2/'; tk=np.load(d+'topk_ids.npy'); tl=np.load(d+'topk_logprobs.npy'); print(tk.shape)
ntok=[len(tok.encode(t).ids) for t in P.text]
def last(arr,i): 
    return arr[i] if arr.ndim==2 else arr[i,ntok[i]-1]
for i in range(6):
    ids=last(tk,i)[:6]; lp=last(tl,i)[:6]
    print(P.form[i],P.val[i][:20],[ (tok.decode([int(t)]),round(float(l),2)) for t,l in zip(ids,lp)])
```