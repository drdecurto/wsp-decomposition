```python
# Build TF pass 8: raw texts ending at key slots (A positive; other slots incl. explanation-first contexts as negatives)
def fmt_obj(d,ind='    '):
    if not d: return '{}'
    return '{\n'+',\n'.join(f'{ind}"{k}": "{v}"' if v is not None else f'{ind}"{k}": null' for k,v in d.items())+'\n  }'
cand3=[r for r in P_ if r['split']=='practice' and r['group_id'] in tuneg and r['id'] not in used and r['id'] not in set(sw) and r['id'] not in {x['id'] for x in tfp}]
random.seed(8); random.shuffle(cand3); tfp8=cand3[:160]
texts8=[];meta8=[]
for r in tfp8:
    gr=json.loads(r['gold_response']); st_=gr['status']
    S='{\n  "status": "'+st_+'",\n  "'
    exl='explanation": '+json.dumps(gr['explanation'],ensure_ascii=False)+',\n  "'
    fac='facts": '+fmt_obj(gr['facts'])+',\n  "'
    ans='answer": '+fmt_obj(gr['answer'])+',\n  "'
    ctx={'A':S,'B':'{\n  "','X1':S+exl,'X2':S+exl+fac,'N3':S+ans,'N5':S+fac}
    for c,comp in ctx.items():
        texts8.append(chat_text(r['prompt'],comp)); meta8.append((r['id'],c,r['view'],st_))
json.dump(texts8,open(W+'/tf8_texts.json','w')); json.dump(meta8,open(W+'/tf8_meta.json','w'))
print(len(texts8), sum(len(tok.encode(t).ids) for t in texts8)); print(repr(texts8[3][-200:]))
```