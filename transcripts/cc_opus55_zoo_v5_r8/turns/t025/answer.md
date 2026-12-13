```python
# Decision-point distribution: logp of ' null', ' "?', ' "' at missing (M) vs present (P); status choice at SB/SN
fd='fwd_2'; ti=np.load(f'{fd}/topk_ids.npy'); tl=np.load(f'{fd}/topk_logprobs.npy')
cls=np.array([i['cls'] for i in items])
def lp(tid):
    out=np.full(len(items),-30.0)
    for i in range(len(items)):
        w=np.where(ti[i]==tid)[0]
        if len(w): out[i]=tl[i,w[0]]
    return out
lnull,lqq,lq=lp(NULL),lp(QQ),lp(Q)
for c in ['M','P']:
    m=cls==c; print(c, 'null',np.median(lnull[m]).round(2),'"?',np.median(lqq[m]).round(2),'"',np.median(lq[m]).round(2), 'argmax null frac',np.mean(ti[m,0]==NULL).round(3), 'argmax "? frac',np.mean(ti[m,0]==QQ).round(3))
print(collections.Counter(tok.id_to_token(int(x)) for x in ti[cls=='M',0]).most_common(6))
for c in ['SB','SN']:
    m=cls==c; print(c, collections.Counter(tok.id_to_token(int(x)) for x in ti[m,0]).most_common(4))
# per-language for M
langs=np.array([byid[i['id']]['language'] for i in items])
print({l:round(float(np.mean(ti[(cls=='M')&(langs==l),0]==NULL)),2) for l in sorted(set(langs))})
```