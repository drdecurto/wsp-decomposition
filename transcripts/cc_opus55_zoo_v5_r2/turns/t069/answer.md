```python
# Center readout: project out the mean other-position activation so typical positions give s~0; recheck separation
mo=X[~y].mean(0); w2=w-(w@mo)/(mo@mo)*mo; s2=X@w2
for t in ['P1','P2','P3','Pin']: print(t, np.round(np.percentile(s2[T==t],[1,50,99]),1))
```