```python
# Hypothesis: original rarely writes fractions; quantify answer formats and accuracy by format.
fm=[]
for g in G:
    if g['expected_status']!='solved': continue
    o=parse(g['response'])
    try: v=str(list(o['answer'].values())[0])
    except: v='NA'
    f='frac' if '/' in v else 'dec' if '.' in v else 'int' if re.fullmatch(r'-?\d+',v) else 'other'
    fm.append((f,g['correct'],g['family']))
fm=pd.DataFrame(fm,columns=['fmt','ok','fam']); print(pd.crosstab(fm.fmt,fm.ok)); print(pd.crosstab(fm.fam,fm.fmt))
```