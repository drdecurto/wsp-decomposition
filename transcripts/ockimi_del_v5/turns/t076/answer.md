```python
# Build an all-token probe at the actual missing-fact value decision: failing '"?"' vs correct null controls.
import json,collections,os,re
# Exact original-response prefixes preserve the context that caused the contract violation.
def value_site(r, wanted='?'):
    try:o=json.loads(r['response']); gg=json.loads(R[r['id']]['gold_response'])
    except:return None
    if o.get('status')!='needs_clarification' or gg.get('status')!='needs_clarification' or o.get('answer')!={}:return None
    of,gf=o.get('facts',{}),gg.get('facts',{})
    dif=[k for k in gf if gf[k] is None and of.get(k)=='?']
    if len(dif)!=1 or any(of.get(k)!=v for k,v in gf.items() if v is not None):return None
    k=dif[0]
    # Locate the exact value in the emitted JSON, robust to whitespace and key order.
    m=re.search(r'"'+re.escape(k)+r'"\s*:\s*"?\?"?',r['response'])
    if not m:return None
    # prefix through colon and whitespace, immediately before the value token
    colon=r['response'].find(':',m.start())
    prefix=r['response'][:colon+1]
    # preserve following whitespace exactly
    j=colon+1
    while j<len(r['response']) and r['response'][j].isspace():j+=1
    prefix=r['response'][:j]
    return k,prefix
nullfails=[]; nullcontrols=[]
for r in G:
    z=value_site(r)
    if z:nullfails.append((r,*z))
    elif r['correct'] and r['view']=='boundary':
        try:o=json.loads(r['response']);gg=json.loads(R[r['id']]['gold_response'])
        except:continue
        nullkeys=[k for k,v in gg.get('facts',{}).items() if v is None]
        if len(nullkeys)==1:
            k=nullkeys[0];m=re.search(r'"'+re.escape(k)+r'"\s*:\s*null',r['response'])
            if m:
                colon=r['response'].find(':',m.start());j=colon+1
                while j<len(r['response']) and r['response'][j].isspace():j+=1
                nullcontrols.append((r,k,r['response'][:j]))
print('sites',len(nullfails),len(nullcontrols))
print('fails by family',collections.Counter(r['family'] for r,k,p in nullfails),'controls',collections.Counter(r['family'] for r,k,p in nullcontrols))
# 10 failures + 6 correct controls, diverse groups/families/languages; avoid duplicates.
def diverse(xs,n):
    out=[];seen=set()
    for x in sorted(xs,key=lambda x:(x[0]['family'],x[0]['language'],x[0]['id'])):
        if x[0]['group_id'] in seen:continue
        out.append(x);seen.add(x[0]['group_id'])
        if len(out)==n:break
    return out
seln=diverse(nullfails,10)+diverse(nullcontrols,6)
texts=[];nm=[]
for r,k,prefix in seln:
    s=''
    for m in R[r['id']]['prompt']:s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    texts.append(s+'<|im_start|>assistant\n'+prefix)
    nm.append({'id':r['id'],'group_id':r['group_id'],'family':r['family'],'language':r['language'],'view':r['view'],'kind':'fail_q' if (r,k,prefix) in nullfails else 'correct_null','key':k,'prefix_tail':prefix[-100:]})
json.dump(texts,open('nullprobe_texts.json','w'),ensure_ascii=False)
json.dump(nm,open('nullprobe_meta.json','w'),ensure_ascii=False,indent=2)
print('selected',len(texts),'total tokens',sum(len(tok.encode(t,add_special_tokens=False).ids) for t in texts))
for m,t in zip(nm,texts):print(m['kind'],m['family'],m['language'],m['key'],repr(t[-90:]))
print('tokens',{s:tok.encode(s,add_special_tokens=False).ids for s in ['null','"','?"','"?','?','needs_clarification']})
```