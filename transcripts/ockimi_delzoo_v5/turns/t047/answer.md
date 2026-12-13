```python
# Hypothesis: recover earlier analysis code from kernel history if available, so cached causal scores can be interpreted exactly rather than guessed.
print('history keys',[k for k in globals() if k in ['In','Out','_ih','_oh','_dh'] or 'hist' in k.lower()])
try:
 ip=get_ipython(); print('ipython',ip); print('history tail',ip.history_manager.input_hist_raw[-12:])
except Exception as e: print(type(e).__name__,str(e)[:200])
# Compact formula checks for cached format scores.
for l in [15,29,35]:
 v=fsd[l]
 print('L',l,'effect vs diff quantiles',np.corrcoef(v['effect'],v['diff'])[0,1],np.corrcoef(v['effect'],v['rat']-v['dec'])[0,1])
 print('diff equals dec-rat maxerr',np.max(np.abs(v['diff']-(v['dec']-v['rat']))))
 print('read norm stats',np.quantile(v['read'],[0,.5,1]),'dnorm',np.quantile(v['dnorm'],[0,.5,1]))
print('actual_gold keys',{l:list(v.keys()) for l,v in list(agd.items())[:1]})
for l in [29,35]:
 v=agd[l]
 for k,x in v.items(): print(l,k,getattr(x,'shape',None),np.quantile(x,[0,.5,1]).round(4).tolist())
```