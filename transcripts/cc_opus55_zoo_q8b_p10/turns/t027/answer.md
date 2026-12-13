```python
# Check next-token distribution at decision position for O vs E
D='fwd_3/'
tki=np.load(D+'topk_ids.npy'); tkl=np.load(D+'topk_logprobs.npy'); print(tki.shape)
def lp_at_last(i,tid):
    row=tki[i]; L=row.shape[0] if row.ndim==2 else None
    # find last valid position
    if row.ndim==2:
        valid=np.where(tkl[i][:,0]==tkl[i][:,0])[0]; t=valid[-1]; ids_,lps=row[t],tkl[i][t]
    else: ids_,lps=row,tkl[i]
    return dict(zip(ids_.tolist(),lps.tolist())).get(tid,-99)
for nm,rg in [('O',range(0,256)),('E',range(256,512))]:
    st_=np.array([lp_at_last(i,2829) for i in rg]); ex=np.array([lp_at_last(i,327) for i in rg])
    print(nm,'mean lp status',st_.mean().round(2),'ex',ex.mean().round(2),'frac ex>status',(ex>st_).mean())
```