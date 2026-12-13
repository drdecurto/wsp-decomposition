```python
# topk is per token: take the last real position per text
meta=json.load(open(f'{fd}/meta.json')); print(meta['note'][:300]); ntok=np.array(meta['n_tokens'])
last=ntok-1
ti=ti[np.arange(len(items)),last]; tl=tl[np.arange(len(items)),last]
lnull,lqq,lq=lp(NULL),lp(QQ),lp(Q)
for c in ['M','P']:
    m=cls==c; print(c, 'null',np.median(lnull[m]).round(2),'"?',np.median(lqq[m]).round(2),'"',np.median(lq[m]).round(2), 'argmax null',np.mean(ti[m,0]==NULL).round(3), 'argmax "?',np.mean(ti[m,0]==QQ).round(3))
print(collections.Counter(tok.id_to_token(int(x)) for x in ti[cls=='M',0]).most_common(6))
for c in ['SB','SN']:
    m=cls==c; print(c, collections.Counter(tok.id_to_token(int(x)) for x in ti[m,0]).most_common(4))
print({l:round(float(np.mean(ti[(cls=='M')&(langs==l),0]==NULL)),2) for l in sorted(set(langs))} if 'langs' in dir() else '')
```