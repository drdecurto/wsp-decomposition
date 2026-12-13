```python
# Compare activation stats: fwd_3 ctx A (last pool) vs fwd_4 decision positions
a=A3[(M3.ctx=='A').values].mean(0); b=X[decmask].mean(0); c_=X[~decmask].mean(0)
cs=lambda u,v: float(u@v/np.linalg.norm(u)/np.linalg.norm(v))
print('cos A3-A vs f4dec %.3f, A3-A vs f4ctrl %.3f, f4dec vs f4ctrl %.3f'%(cs(a,b),cs(a,c_),cs(b,c_)))
print('norms',np.linalg.norm(a),np.linalg.norm(b),np.linalg.norm(c_))
print('fwd3 n_tokens sample',json.load(open(F3+'meta.json'))['n_tokens'][:5], 'pool',json.load(open(F3+'meta.json')).get('pool'))
# what's the token at fwd_4 dec positions
i=0;t=dec[0][-1]; ids_=tok.encode(chat_text(Pid[it2[0]['id']]['prompt'],it2[0]['completion'])).ids
print(len(ids_),NT4[0], repr(tok.decode(ids_[t-3:t+1])), repr(tok.decode(ids_[t+1:t+3])))
```