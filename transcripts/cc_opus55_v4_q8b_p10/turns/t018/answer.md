```python
# Write texts file: 449 plain + 449 instructed, both ending at '"<key>": "'
texts=[];meta=[]
for _,x in sol.iterrows():
    s=x.prompt[0]['content']; u=x.prompt[1]['content']; k=firstkey(u)
    pre='{\n  "status": "solved",\n  "answer": {\n    "'+k+'": "'
    for cond,uu in [('plain',u),('instr',u+INSTR)]:
        texts.append(tpl(s,uu,pre)); meta.append((x.id,cond))
json.dump(texts,open('tf2_texts.json','w')); json.dump(meta,open('tf2_meta.json','w'))
print(len(texts), max(len(tok.encode(t).ids) for t in texts)); print(texts[1][-400:])
```