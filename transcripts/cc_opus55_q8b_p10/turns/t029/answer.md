```python
# Hypothesis: inspect wrong_facts and wrong_status failures for a second mechanism.
for cat in ['wrong_facts','wrong_status']:
    sub=gd[gd.failure==cat]
    print('=====',cat, sub.family.value_counts().to_dict())
    for _,x in sub.sample(6,random_state=1).iterrows():
        gj=json.loads(byid.loc[x.id].gold_response)
        try: rj=json.loads(x.response); rf=rj.get('facts'); rs=rj.get('status')
        except: rf=rs='?'
        print('#',x.language,x.view,x.family,'gold',gj['status'],gj['facts'],'| resp',rs,rf)
```