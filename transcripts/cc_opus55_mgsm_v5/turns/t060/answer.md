```python
# Hypothesis: sw responses written in English are more accurate than those written in Swahili. Measure using all generations.
allg=pd.concat([g1.set_index('id'), o6, o5, o4.set_index('id')])
allg=allg[~allg.index.duplicated()]
def is_en(s):
    w=re.findall(r'[A-Za-z]+',s[:300].lower()); 
    en=set('the of and is to so has each total she he they per in a an are cost costs for there'.split())
    return np.mean([t in en for t in w]) if w else 0
for L_ in ['sw','te','bn','ru','ja','th']:
    s_=allg[allg.language==L_].copy(); s_['en']=s_.response.map(is_en)>0.25
    print(L_, len(s_), s_.groupby('en').correct.agg(['mean','count']).round(2).to_dict())
```