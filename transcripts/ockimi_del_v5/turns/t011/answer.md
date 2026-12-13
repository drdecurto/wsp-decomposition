```python
# Fix the answer-span parser and create balanced teacher-forced decision-point prefixes.
import re,json,collections,os,numpy as np
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}; gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
def answer_span(text):
 m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*(?:")?',text)
 if not m:return None
 start=m.end()
 m2=re.match(r'-?\d+(?:\.\d+)?(?:/\d+)?',text[start:])
 if not m2:return None
 return (start,start+len(m2.group(0)),m2.group(0))
num_candidates=[]
for g in gen:
 r=byid[g['id']]; e=json.loads(r['gold_response']); os=answer_span(g['response']); gs=answer_span(r['gold_response'])
 if not os or not gs or len(e['answer'])!=1 or g['expected_status']!='solved':continue
 op=g['response'][os[0]:os[1]]; gp=r['gold_response'][gs[0]:gs[1]]
 if '.' in op and '/' in gp:num_candidates.append((g,os,gs))
print('numeric candidates',len(num_candidates),collections.Counter(byid[g['id']]['family'] for g,_,_ in num_candidates))
# sort by stable hash and greedily balance families
num_candidates.sort(key=lambda z:z[0]['id'])
sel=[];fc=collections.Counter()
while num_candidates and len(sel)<96:
 best=min(range(len(num_candidates)),key=lambda i:(fc[byid[num_candidates[i][0]['id']]['family']],i))
 z=num_candidates.pop(best);sel.append(z);fc[byid[z[0]['id']]['family']]+=1
items=[];meta=[]
for g,os,gs in sel:
 r=byid[g['id']]
 odot=g['response'].find('.',os[0],os[1]); gslash=r['gold_response'].find('/',gs[0],gs[1])
 if odot<0 or gslash<0:continue
 items.append({'id':r['id'],'completion':g['response'][:odot]});meta.append({'case':'dot','id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
 items.append({'id':r['id'],'completion':r['gold_response'][:gslash]});meta.append({'case':'slash','id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
missq=[];missnull=[]
for g in gen:
 r=byid[g['id']]; e=json.loads(r['gold_response'])
 if not any(v is None for v in e['facts'].values()):continue
 fpos=g['response'].find('"facts"')
 for typ,lst,token in [('q',missq,'?'),('null',missnull,'null')]:
  pos=g['response'].find(token,fpos)
  if pos>=0:lst.append((g,pos));break
print('missing candidates',len(missq),len(missnull))
for case,lst in [('q',missq[:32]),('null',missnull[:32])]:
 for g,pos in lst:
  r=byid[g['id']];items.append({'id':r['id'],'completion':g['response'][:pos]});meta.append({'case':case,'id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
json.dump(items,open(WORK+'/tf_items.json','w'));json.dump(meta,open(WORK+'/tf_meta.json','w'))
print('items',len(items),collections.Counter(m['case'] for m in meta),'families',fc)
print('dot prefix',repr(items[0]['completion'][-80:]))
req={'type':'teacher_forced','model':'original','items_file':WORK+'/tf_items.json','return':{'token_logprobs':True,'topk':30,'mlp_act':list(range(36)),'pool':'last'}}
json.dump(req,open(WORK+'/forward2.json','w'))
print('request ready')
```