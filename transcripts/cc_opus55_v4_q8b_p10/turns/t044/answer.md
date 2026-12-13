```python
# Select 16 boundary items (gold has a null fact) for an all-token teacher-forced pass: 10 gen_1 '?' failures + 6 null successes; check dev/conf split
sp=pd.read_csv('splits.csv'); print(sp.head(2).to_dict('records'), sp.iloc[:,1].value_counts().to_dict() if sp.shape[1]>1 else '')
print(len(dev_g), len(conf_g), TUNE_F, TRANS_F)
fail_q=[];succ=[]
for _,r in bd.iterrows():
    gr_=json.loads(gold_by_id[r.id]); miss=[k for k,v in gr_['facts'].items() if v is None]
    if not miss: continue
    try: o=json.loads(r.response)
    except Exception: continue
    v_=o.get('facts',{}).get(miss[0],'<a>')
    (fail_q if v_=='?' else succ if v_ is None else []).append((r.id,r.language,r.family))
print(len(fail_q),len(succ)); print(succ)
```