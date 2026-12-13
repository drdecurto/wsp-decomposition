```python
# Hypothesis: wrong_answer dominates; inspect some wrong_answer responses vs gold, esp. in es/it.
pd.set_option('display.width',250)
print(pd.crosstab(gd.family, gd.failure).to_string()); print(pd.crosstab(gd.language, gd.failure).to_string())
wa=gd[gd.failure=='wrong_answer']
for _,x in wa.sample(8,random_state=0).iterrows():
    print('##',x.language,x.view,x.family,'| GOLD',byid.loc[x.id].gold_response[:150]); print('   RESP',x.response[:300].replace('\n',' '))
```