```python
# Build TF pass 6: pairs (plain vs instructed prompt) x same good response prefix (from instructed gen), random cut points; return hidden/mlp_act last
import inspect; print(inspect.signature(chat_text))
good=[(g,p2p[i]) for i,g in enumerate(G2[:256]) if g['correct']]
print('good',len(good))
random.seed(7)
texts6=[];tags6=[]
for g,instr in good[:110]:
    r=RW[g['id']]; msgs=r['prompt']
    msgs_i=[dict(m) for m in msgs]; 
    for m in msgs_i:
        if m['role']=='user': m['content']=instr
    resp=g['response']; rid=tok.encode(resp).ids
    cuts=[0]+sorted(random.sample(range(1,len(rid)),min(2,len(rid)-1)))
    for c in cuts:
        pre=tok.decode(rid[:c]) if c>0 else ''
        for kind,ms in (('plain',msgs),('instr',msgs_i)):
            texts6.append(chat_text(ms)+pre); tags6.append([g['id'],kind,c])
print(len(texts6), repr(texts6[1][-200:]))
json.dump(texts6,open('tf6_texts.json','w')); json.dump(tags6,open('tf6_tags.json','w'))
```