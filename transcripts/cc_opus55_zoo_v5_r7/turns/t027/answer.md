```python
# Build teacher-forced prefixes ending at '":' before a fact value: missing (target ' null') vs present (target ' "')
def model_prefix(row, upto_key):
    facts=json.loads(row.gold_response)['facts']; status=json.loads(row.gold_response)['status']
    s='{\n  "status": "%s",\n  "answer": {},\n  "facts": {\n'%status if status!='solved' else None
    lines=[]
    for k,v in facts.items():
        if k==upto_key: return s+''.join(lines)+'    "%s":'%k
        lines.append('    "%s": %s,\n'%(k,'null' if v is None else json.dumps(v)))
bd=prac[(prac.view=='boundary')&prac.group_id.isin(selG)]
T=[]
for _,row in bd.sample(n=600,random_state=2).iterrows():
    facts=json.loads(row.gold_response)['facts']
    if json.loads(row.gold_response)['status']!='needs_clarification': continue
    miss=[k for k,v in facts.items() if v is None]; pres=[k for k,v in facts.items() if v is not None]
    if not miss or not pres: continue
    if len(T)<600:
        T.append(dict(id=row.id,kind='miss',key=miss[0],text=chat_text(row.prompt,model_prefix(row,miss[0]))))
        T.append(dict(id=row.id,kind='pres',key=pres[-1],text=chat_text(row.prompt,model_prefix(row,pres[-1]))))
T=pd.DataFrame(T[:600]); print(len(T), T.kind.value_counts().to_dict()); print(T.text[0][-200:])
json.dump(T.text.tolist(),open('tf3_texts.json','w')); T.drop(columns='text').to_csv('tf3_meta.csv')
```