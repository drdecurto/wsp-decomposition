```python
# Boundary decision-point texts: prefix ends at '"<missing_key>":' ; next token ' null' vs ' "?"'. Two conditions: orig vs system without the '?' sentence
NULL=tok.encode(' null').ids[0]; QQ=tok.encode(' "?"').ids; print(NULL,QQ)
QQ=QQ[0]
bd=d[(d['view']=='boundary')&(d.half=='dev')].merge(G[['prompt','gold_response']],left_on='id',right_index=True)
bd=bd.groupby('family',group_keys=False).apply(lambda x:x.sample(80,random_state=0))
SENT="Missing fields are shown as ?."
print(sum(SENT in p[0]['content'] for p in bd.prompt), len(bd))
def bprefix(gr,u):
    keys=[k.strip() for k in re.search(r'JSON facts keys: ([^\n]+?)\.\n',u).group(1).split(',')]
    s='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n'
    for k in keys:
        v=gr['facts'][k]
        if v is None: return s+f'    "{k}":', k
        s+=f'    "{k}": "{v}",\n'
texts3=[];meta3=[]
for _,x in bd.iterrows():
    gr=json.loads(x.gold_response); s=x.prompt[0]['content']; u=x.prompt[1]['content']
    pre,k=bprefix(gr,u)
    for cond,ss in [('orig',s),('noq',s.replace(' '+SENT,''))]:
        texts3.append(tpl(ss,u,pre)); meta3.append((x.id,cond,x.family,x.language))
json.dump(texts3,open('tf3_texts.json','w')); json.dump(meta3,open('tf3_meta.json','w'))
print(len(texts3)); print(texts3[0][-200:])
```