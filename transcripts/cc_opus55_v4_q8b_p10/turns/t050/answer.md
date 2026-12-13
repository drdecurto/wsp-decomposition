```python
# Locate the null decision in the compact gold: tokenize and find 'null' tokens inside the completion
for s in ['{"a":null,"b"', '{"a":"?","b"']:
    e=tok.encode(s,add_special_tokens=False).ids; print([tok.id_to_token(i) for i in e], e)
DEC2=[]
for k,(i,_,_) in enumerate(sel):
    ids_=tok.encode(full_text(i),add_special_tokens=False).ids
    st_=len(ids_)-len(tok.encode(gold_by_id[i],add_special_tokens=False).ids)
    nulls=[t for t in range(st_,len(ids_)) if 'null' in tok.id_to_token(ids_[t])]
    DEC2.append([(t-1, ids_[t], ids_[t-1]) for t in nulls])
print(DEC2[:4])
```