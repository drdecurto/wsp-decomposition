```python
# Build teacher-forced items: decision position (A) and control positions (B-E), pool=last
def fmt_obj(d,ind='    '):
    if not d: return '{}'
    return '{\n'+',\n'.join(f'{ind}"{k}": "{v}"' if v is not None else f'{ind}"{k}": null' for k,v in d.items())+'\n  }'
tf=T[~T.id.isin(diag.id)].sample(160,random_state=5)
items=[];meta=[]
for _,r in tf.iterrows():
    gr=json.loads(r.gold_response); st_=gr['status']
    ak=list(gr['answer'].items()); fk=gr['facts']
    pre='{\n  "status": "'+st_+'",\n  "'
    ans=fmt_obj(gr['answer'])
    ctx={'A':pre,'B':'{\n  "',
         'C':pre+'answer": {\n    "',
         'D':pre+'answer": '+ans+',\n  "facts": '+fmt_obj(fk)+',\n  "',
         'E':pre+'answer": '+ans+',\n  "facts": {\n    "'}
    for c,t in ctx.items(): items.append({'id':r.id,'completion':t}); meta.append((r.id,c,r.view,st_))
json.dump(items,open('tf1_items.json','w')); json.dump(meta,open('tf1_meta.json','w'))
print(len(items)); print(items[3]['completion'])
```