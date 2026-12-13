```python
# Build teacher-forced items at decision points: P1 after status line, P2 after facts block (from variant-A outputs)
A=G2[G2['var']=='A']
items=[];tags=[]
for x in A.itertuples():
    r=x.response
    m=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*")',r)
    m2=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*"facts":\s*\{[^{}]*\},\s*")',r)
    if m and m2:
        items.append({'id':x.id,'completion':m.group(1)}); tags.append((x.id,'P1'))
        items.append({'id':x.id,'completion':m2.group(1)}); tags.append((x.id,'P2'))
        # mid-explanation control
        j=r.find('"explanation"'); 
        if j>0: items.append({'id':x.id,'completion':r[:j+40]}); tags.append((x.id,'P0'))
print(len(items)); print(repr(items[1]['completion'][-80:]))
json.dump(items,open('tf3_items.json','w')); json.dump(tags,open('tf3_tags.json','w'))
```