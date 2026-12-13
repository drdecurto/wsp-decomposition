```python
# Hypothesis: the key decision is the first token of the answer value (numerator digit vs decimal quotient digit).
# Build teacher-forced items: gold prefix up to the first answer value, to read mlp_act at that decision position.
tuneP=P[P.group_id.isin(tune)&(P.view!='boundary')]
items=[];meta=[]
for _,r in tuneP.sample(frac=1,random_state=2).iterrows():
    gr=r.gold_response
    if not gr.startswith('{"answer":{"'): continue
    gd=json.loads(gr)
    if not gd['answer']: continue
    k0=list(gd['answer'].keys())[0]; v=gd['answer'][k0]
    pre='{"answer":{"%s":"'%k0
    assert gr.startswith(pre)
    items.append({'id':r.id,'completion':pre}); meta.append(dict(id=r.id,val=v,first=tok.encode(v,add_special_tokens=False).ids[0],fam=r.family,lang=r.language,view=r.view))
    if len(items)>=640: break
json.dump(items,open('tf2_items.json','w')); pd.DataFrame(meta).to_csv('tf2_meta.csv',index=False)
print(len(items), items[0], meta[0])
```