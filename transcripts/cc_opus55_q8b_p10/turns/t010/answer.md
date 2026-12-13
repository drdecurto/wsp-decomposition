```python
# Hypothesis (cont.): inspect wrong_answer examples.
byid=df.set_index('id')
for _,x in wa.sample(10,random_state=0).iterrows():
    print('##',x.language,x.view,x.family,'| GOLD',byid.loc[x.id].gold_response[:130]); print('   RESP',x.response[:260].replace('\n',' '))
```