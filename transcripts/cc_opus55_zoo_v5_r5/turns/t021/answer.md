```python
# Hypothesis: verify ordering (items vs texts) and the first-key distribution at the last position
D='fwd_3/'; meta=json.load(open(D+'meta.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in meta.items()})
tki=np.load(D+'topk_ids.npy'); tkl=np.load(D+'topk_logprobs.npy'); print(tki.shape)
STATUS=tok.token_to_id('status'); EX=tok.token_to_id('ex'); print(STATUS,EX)
lp=np.load(D+'token_logprobs.npy'); L=(~np.isnan(lp)).sum(1)  # number of valid
def lastk(i):
    t=L[i]  # last position index = L[i] (positions are 0..L)
    return tki[i,t], tkl[i,t]
for i in [0,1,256,257,512,513]:
    ids_,lps=lastk(i); print(i,[(tok.id_to_token(a),round(float(b),2)) for a,b in zip(ids_[:4],lps[:4])])
```