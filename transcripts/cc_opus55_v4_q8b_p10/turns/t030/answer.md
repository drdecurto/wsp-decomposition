```python
# Fix: d already has prompt/gold_response
bd=d[(d['view']=='boundary')&(d.half=='dev')]
bd=bd.groupby('family',group_keys=False).apply(lambda x:x.sample(80,random_state=0))
print(sum(SENT in p[0]['content'] for p in bd.prompt), len(bd))
texts3=[];meta3=[]
for _,x in bd.iterrows():
    gr=json.loads(x.gold_response); s=x.prompt[0]['content']; u=x.prompt[1]['content']
    pre,k=bprefix(gr,u)
    for cond,ss in [('orig',s),('noq',s.replace(' '+SENT,''))]:
        texts3.append(tpl(ss,u,pre)); meta3.append((x.id,cond,x.family,x.language))
json.dump(texts3,open('tf3_texts.json','w')); json.dump(meta3,open('tf3_meta.json','w'))
print(len(texts3)); print(texts3[0][-150:])
```