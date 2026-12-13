```python
# Build a teacher-forced localization panel at the exact decision points: decimal point vs fraction slash, and '?' vs null for missing facts.
import re,json,collections,os,random
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
# reload self-contained if needed
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]

def answer_span(text):
 m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*(?:")?',text)
 if not m:return None
 start=m.end(); end=start
 if start<len(text) and text[start]=='"':start+=1
 # numeric answer prefix, including optional minus
 m2=re.match(r'-?\d+(?:\.\d+)?(?:/\d+)?',text[start:])
 if not m2:return None
 return start,start+len(m2.group(0)),m2.group(0)

def missing_spans(text):
 return [(m.start(),m.group(0)) for m in re.finditer(r'\?|null',text)]
num_candidates=[]
for g in gen:
 r=byid[g['id']]; e=json.loads(r['gold_response'])
 os=answer_span(g['response']); gs=answer_span(r['gold_response'])
 if not os or not gs or len(e['answer'])!=1 or g['expected_status']!='solved':continue
 op=os and g['response'][os[0]:os[2]]; gp=r['gold_response'][gs[0]:gs[2]]
 if '.' in op and '/' in gp:
  # prioritize exact/near values, then all families/languages balanced later
  num_candidates.append((g,os,gs))
print('numeric candidates',len(num_candidates),collections.Counter(byid[g['id']]['family'] for g,_,_ in num_candidates))
# deterministic stratified sample up to 96 pairs, preserving families and languages
num_candidates.sort(key=lambda z:(z[0]['family'],z[0]['language'],z[0]['id']))
# evenly stride after sorting by family/lang to cover strata
if len(num_candidates)>96:
 idx=np.linspace(0,len(num_candidates)-1,96).round().astype(int)
 num_candidates=[num_candidates[i] for i in idx]
items=[];meta=[]
for j,(g,os,gs) in enumerate(num_candidates):
 r=byid[g['id']]
 # original prefix ends immediately before dot; gold prefix ends immediately before slash
 odot=g['response'].find('.',os[0],os[1]); gslash=r['gold_response'].find('/',gs[0],gs[1])
 if odot<0 or gslash<0:continue
 items.append({'id':r['id'],'completion':g['response'][:odot]});meta.append({'case':'dot','id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
 items.append({'id':r['id'],'completion':r['gold_response'][:gslash]});meta.append({'case':'slash','id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
# Missing-fact contexts: original '?' outputs and original-correct null outputs, truncate immediately before token.
missq=[];missnull=[]
for g in gen:
 r=byid[g['id']]; e=json.loads(r['gold_response'])
 if not any(v is None for v in e['facts'].values()):continue
 # find the corresponding missing value in output robustly by '?' or null; prefix at last such occurrence in facts
 for typ,lst,token in [('q',missq,'?'),('null',missnull,'null')]:
  pos=g['response'].find(token,g['response'].find('"facts"'))
  if pos>=0:
   lst.append((g,pos));break
print('missing candidates',len(missq),len(missnull))
missq=missq[:32];missnull=missnull[:32]
for case,lst in [('q',missq),('null',missnull)]:
 for g,pos in lst:
  r=byid[g['id']]
  items.append({'id':r['id'],'completion':g['response'][:pos]})
  meta.append({'case':case,'id':r['id'],'family':r['family'],'language':r['language'],'view':r['view']})
json.dump(items,open(WORK+'/tf_items.json','w'))
json.dump(meta,open(WORK+'/tf_meta.json','w'))
print('items',len(items),collections.Counter(m['case'] for m in meta))
print('example dot prefix',repr(items[0]['completion'][-100:]))
print('example q prefix',repr(items[-1]['completion'][-100:]))
req={'type':'teacher_forced','model':'original','items_file':WORK+'/tf_items.json','return':{'token_logprobs':True,'topk':30,'mlp_act':list(range(36)),'pool':'last'}}
json.dump(req,open(WORK+'/forward2.json','w'))
```