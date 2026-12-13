```python
# FIX the two empty probe sets: intpart (decimal answers often unquoted numbers) and fact_present
import json, collections, re, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
texts=json.load(open(W+'/tf5_texts.json')); tmeta=json.load(open(W+'/tf5_meta.json'))
def chat_text(sys,user,completion):
    return ('<|im_start|>system\n'+sys+'<|im_end|>\n<|im_start|>user\n'+user
            +'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+completion)
def add(pid,completion,tag,extra=None):
    d=prac[pid]
    texts.append(chat_text(d['prompt'][0]['content'],d['prompt'][-1]['content'],completion))
    m={'id':pid,'tag':tag}; m.update(extra or {}); tmeta.append(m)
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
# intpart: find answer value in RAW text via regex (quoted or unquoted decimal)
nip=0
for r in g1:
    if nip>=36: break
    if r['expected_status']!='solved' or r['failure']!='wrong_answer': continue
    t=r['response']
    mm=re.search(r'"\s*:\s*"?(\d+)\.(\d+)"?',t)   # first decimal number with intpart
    if not mm: continue
    ip=mm.group(1)
    # make sure we cut right after intpart digits
    cut=mm.start(1)+len(ip)
    add(r['id'],t[:cut],'intpart',{'intpart':ip,'dec':mm.group(0)[:20]})
    nip+=1
print('intpart added',nip)
# fact_present: facts value start (quoted digits or bare digits)
npres=0
for r in g1:
    if npres>=26: break
    if r['view']=='boundary' or r['expected_status']!='solved': continue
    t=r['response']
    fm=re.search(r'"facts"\s*:\s*\{',t)
    if not fm: continue
    km=re.search(r'"(\w+)"\s*:\s*("|\d)',t[fm.end():])
    if not km: continue
    cut=fm.end()+km.end()
    add(r['id'],t[:cut],'fact_present',{'key':km.group(1)})
    npres+=1
print('fact_present added',npres)
# also: after full int value in facts (where next token should be quote/comma, check FPR there)
nfi=0
for r in g1:
    if nfi>=20: break
    if r['view']=='boundary' or r['expected_status']!='solved': continue
    t=r['response']
    fm=re.search(r'"facts"\s*:\s*\{',t)
    if not fm: continue
    km=re.search(r'"(\w+)"\s*:\s*"(\d+)"',t[fm.end():])
    if not km: continue
    cut=fm.end()+km.end()
    add(r['id'],t[:cut],'facts_int_done',{'key':km.group(1),'val':km.group(2)})
    nfi+=1
print('facts_int_done added',nfi)
json.dump(texts,open(W+'/tf5_texts.json','w'),ensure_ascii=False)
json.dump(tmeta,open(W+'/tf5_meta.json','w'),ensure_ascii=False)
lens=[len(tok.encode(t).ids) for t in texts]
print('pass-5 texts',len(texts),'token total',sum(lens),'max',max(lens))
print('tags',dict(collections.Counter(m['tag'] for m in tmeta)))
```