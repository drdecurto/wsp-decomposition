```python
# Build paired same-value rational/decimal prefixes for 16-text all-token localization; use only decimal-equivalent failures.
def goldval(r):
    try: return json.loads(byid[r['id']]['gold_response'])['answer']
    except: return {}
def dec_equiv_info(r):
    if r['failure']!='wrong_answer': return None
    try: out=json.loads(r['response']); ga=goldval(r); oa=out['answer']
    except: return None
    if len(ga)!=1 or len(oa)!=1: return None
    k=next(iter(ga)); gv=str(ga[k]); ov=str(oa[k])
    if '/' not in gv or '.' not in ov: return None
    try:
        if abs(float(Fraction(gv))-float(ov))>1e-7*max(1,abs(float(Fraction(gv)))): return None
    except: return None
    return k,gv,ov
cand2=[]
for r in g1:
    z=dec_equiv_info(r)
    if z: cand2.append((r,z))
print('decimal equivalent candidates',len(cand2),Counter(r['family'] for r,z in cand2),Counter(r['language'] for r,z in cand2))
# select 8 diverse, avoid tune groups where possible
chosen=[]; seen=set()
for r,z in sorted(cand2,key=lambda rz:(rz[0]['family'],rz[0]['language'])):
    if r['group_id'] in seen: continue
    chosen.append((r,z));seen.add(r['group_id'])
    if len(chosen)>=8: break
# if not enough fill
if len(chosen)<8: chosen=cand2[:8]
texts=[]; pairmeta=[]
def raw_prefix(r,prefix):
    msgs=byid[r['id']]['prompt']
    s=''
    for m in msgs:
        s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    s+='<|im_start|>assistant\n'+prefix
    return s
for r,(k,gv,ov) in chosen:
    num=gv.split('/')[0]
    ip=ov.split('.')[0]
    base='{\n  "status": "solved",\n  "answer": {\n    "'+k+'": "'
    for typ,val in [('rational',num),('decimal',ip)]:
        texts.append(raw_prefix(r,base+val))
        pairmeta.append({'id':r['id'],'family':r['family'],'language':r['language'],'type':typ,'gold':gv,'out':ov,'prefix_value':val})
json.dump(texts,open(W+'/pair_texts.json','w'),ensure_ascii=False)
json.dump(pairmeta,open(W+'/pair_meta.json','w'),ensure_ascii=False)
print('n',len(texts),'meta',pairmeta)
print('lens',[len(tok.encode(x,add_special_tokens=False).ids) for x in texts])
print('sample end',texts[0][-250:])
```