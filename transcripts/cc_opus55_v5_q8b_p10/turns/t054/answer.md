```python
# Remove controls identical to target position; recheck; also simple mean-difference key
import warnings; warnings.filterwarnings('ignore')
jt={l[0]:l[2] for l in lab6 if l[1]=='tgt'}
dup=np.array([l[1]!='tgt' and l[2]==jt.get(l[0]) for l in lab6]); print('dups',dup.sum())
keep=~dup
for L_ in [24,30,33,34]:
    A=np.load(F6+f'mlp_act_L{L_}.npy')
    for alpha in [10,100]:
        pr=np.zeros(len(y))
        for f in range(4):
            tr=(fd!=f)&keep; m_=Ridge(alpha=alpha,fit_intercept=False).fit(A[tr],y[tr]); pr[fd==f]=m_.predict(A[fd==f])
        c_=(y==0)&keep
        print(L_,alpha,'tgt5%',np.percentile(pr[y==1],5).round(2),'ctl max',np.abs(pr[c_]).max().round(2),'99%',np.percentile(np.abs(pr[c_]),99).round(2), {k_:np.abs(pr[c_&(lb==k_)]).max().round(2) for k_ in ['key2','qrand','rand']})
```