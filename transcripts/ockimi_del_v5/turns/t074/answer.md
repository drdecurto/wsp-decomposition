```python
# Select 16 original failures with recoverable arithmetic, then build exact decision-point texts for a final dense original-vs-edited probe.
import json,collections,os,re
from fractions import Fraction
# First pair each baseline response with gold, and require exact facts/status and wrong numeric answer.
repair=[]
for r in G:
    if r['correct'] or r['family'] not in ['affine','rate','mean','energy','variance']:continue
    try:o=json.loads(r['response']); gg=json.loads(R[r['id']]['gold_response'])
    except:continue
    if o.get('status')!=gg.get('status') or o.get('facts')!=gg.get('facts'):continue
    if set(o.get('answer',{}))!=set(gg.get('answer',{})) or len(gg.get('answer',{}))!=1:continue
    k=next(iter(gg['answer'])); gv=str(gg['answer'][k]); ov=str(o['answer'][k])
    if '/' not in gv:continue
    # exact decimal, or explanation explicitly derives numerator/denominator
    exact=False
    try:exact=Fraction(ov)==Fraction(gv)
    except:pass
    derived=bool(re.search(r'(?<!\d)'+re.escape(gv.split('/')[0])+r'\s*/\s*'+re.escape(gv.split('/')[1])+r'(?!\d)',r['response']))
    if exact or derived:repair.append((r,k,gv,ov,exact,derived))
print('repair pool',len(repair),collections.Counter((r['family'],ex,de) for r,k,g,o,ex,de in repair))
# choose 8 group/language-diverse, prioritize exact decimals then derived
chosen=[];seen=set()
for z in sorted(repair,key=lambda z:(not z[4],z[0]['family'],z[0]['language'])):
    r=z[0]
    if r['group_id'] in seen:continue
    chosen.append(z);seen.add(r['group_id'])
    if len(chosen)==8:break
texts=[];pm=[]
def rawpref(r,pref):
    s=''
    for m in R[r['id']]['prompt']:
        s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    return s+'<|im_start|>assistant\n'+pref
for r,k,gv,ov,ex,de in chosen:
    base='{\n  "status": "solved",\n  "answer": {\n    "'+k+'": "'
    # rational at last numerator digit vs decimal at integer-part last digit
    for typ,val in [('rational',gv.split('/')[0]),('decimal',ov.split('.')[0] if '.' in ov else ov)]:
        texts.append(rawpref(r,base+val));pm.append({'id':r['id'],'type':typ,'family':r['family'],'language':r['language'],'view':r['view'],'gold':gv,'out':ov,'exact':ex,'derived':de,'prefix_value':val})
json.dump(texts,open('finalpair_texts.json','w'),ensure_ascii=False)
json.dump(pm,open('finalpair_meta.json','w'),ensure_ascii=False,indent=2)
print('chosen')
for z in chosen:print(z[0]['id'],z[0]['family'],z[0]['language'],z[2],z[3],z[4:])
print('tokens',sum(len(tok.encode(t,add_special_tokens=False).ids) for t in texts),[len(tok.encode(t,add_special_tokens=False).ids) for t in texts])
print('final texts saved',len(texts))
```