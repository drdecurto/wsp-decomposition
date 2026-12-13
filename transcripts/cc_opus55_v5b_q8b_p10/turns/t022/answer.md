```python
# Build 16 items: model's own gen_1 responses (diverse), for per-token analysis (pool=all)
sel=[];seen=set()
g1=pd.DataFrame(g)
cand=g1.sample(frac=1,random_state=3)
for _,x in cand.iterrows():
    key=(x.language)
    if key in seen or not x.response.lstrip().startswith('{\n  "status"'): continue
    seen.add(key); sel.append(x)
    if len(sel)==13: break
# add 3 non-solved
for _,x in cand[cand.expected_status!='solved'].iterrows():
    if len(sel)==16: break
    if x.id not in [s.id for s in sel]: sel.append(x)
items2=[{'id':x.id,'completion':x.response} for x in sel]
json.dump(items2,open('tf2_items.json','w'))
print([(x.language,x.view,x.expected_status,x.completion_tokens) for x in sel])
```