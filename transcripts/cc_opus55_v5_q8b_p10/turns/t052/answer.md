```python
# Logit gap at target; find neurons selective for first-key position
F6='fwd_6/'; lab6=json.load(open('tf6_lab.json')); lb=np.array([l[1] for l in lab6])
tki=np.load(F6+'topk_ids.npy'); tkl=np.load(F6+'topk_logprobs.npy'); print(tki.shape)
ntk=np.array([len(tok.encode(t).ids) for t in texts])
last_ids=tki[np.arange(len(texts)),ntk-1]; last_lp=tkl[np.arange(len(texts)),ntk-1]
tg=np.where(lb=='tgt')[0]
def lp_of(i,tid):
    w=np.where(last_ids[i]==tid)[0]; return last_lp[i,w[0]] if len(w) else -99
print('status lp', np.median([lp_of(i,2829) for i in tg]), 'ex lp', np.median([lp_of(i,327) for i in tg]), 'ex in top20', np.mean([lp_of(i,327)>-99 for i in tg]))
print(Counter(tok.decode([int(last_ids[i,1])]) for i in tg).most_common(5))
for L_ in [30,32,33,34,35]:
    A=np.load(F6+f'mlp_act_L{L_}.npy'); At=A[lb=='tgt']; Ac=A[lb!='tgt']
    sel=(At.min(0)) - np.abs(Ac).max(0)
    top=np.argsort(-sel)[:3]
    print(L_, [(int(j), round(float(At[:,j].min()),2), round(float(At[:,j].mean()),2), round(float(np.abs(Ac[:,j]).max()),2)) for j in top])
```