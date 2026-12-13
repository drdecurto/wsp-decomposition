```python
# Shift predicted from ru-specific subset only
sub=[(31,10023),(35,7079),(34,5669),(33,6195),(34,1921),(31,12040),(32,647),(33,1338)]
sh=-sum(Cs[k] for k in sub)
for kind in ['Answer','other','bold']:
    m=dec_m&ru&(T.kind==kind).values
    print(kind, m.sum(), 'cur', np.round((lA-lO)[m],1)[:15], 'shift', np.round(sh[m],1)[:15])
print('non-ru shift mean', sh[dec_m&~ru].mean().round(2), 'ctl ru', sh[(T.pos=="ctl").values&ru].mean().round(2), 'ctl nonru', sh[(T.pos=="ctl").values&~ru].mean().round(2))
```