```python
# Hypothesis: candidate ru-keyword neurons are selective to the final-line position (low activity at ru mid-response line starts).
ru_ctl=((T.lang=='ru')&ctl).values
cand=[(31,10023),(35,7079),(34,5669),(33,6195),(34,1921),(31,12040),(32,647),(33,1338),(34,8397),(32,3872),(34,228),(35,3300)]
for L,i in cand:
    a=DLA[L][0][:,i]
    print(L,i,'ru_dec %.1f ru_ctl %.1f nonru_dec %.1f nonru_ctl %.1f | ruA %.1f ruO %.1f'%(a[ru_dec].mean(),a[ru_ctl].mean(),a[nonru_dec].mean(),a[ctl&~ru_ctl].mean(),a[ruA].mean(),a[ruO].mean()))
```