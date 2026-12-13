```python
# Hypothesis: build matched with/without-suffix texts truncated at 4 points of derivation-first responses (gen_3 correct-first)
random.seed(1)
G3ok=[g for g in G3 if str(g['correct'])=='True']; G3bad=[g for g in G3 if str(g['correct'])!='True' and g['failure']!='cut_at_max_tokens']
src=(G3ok+G3bad)[:128]
texts=[]; tinfo=[]
for g in src:
    i_=g['id']; resp=g['response']; s=sysm(i_); u=usrm(i_)
    ie=resp.find('"explanation"'); ia=resp.find('"answer"')
    cuts=[0, max(ie,1), (ie+ia)//2 if ia>ie>0 else len(resp)//2, max(ia,1)]
    for ci,c in enumerate(cuts):
        for cond,uu in (('S',u+suffix),('N',u)):
            texts.append(tmpl(s,uu,resp[:c])); tinfo.append((i_,ci,cond))
print(len(texts), len(G3ok), sum(len(tok.encode(t).ids) for t in texts))
json.dump(texts,open('tf4_texts.json','w')); json.dump(tinfo,open('tf4_info.json','w'))
```