Key insight so far: at vstart ~50% of frac-gold problems already have the copy-plan (top1 = numerator's first digit), yet only 6% of free-run answers are fractions — so the plan collapses mid-value (at numerator continuation or at the '/' decision). Pass 6 will measure the full cascade. Also adding the null-vs-"?" decision measurement.```python
# BUILD pass-6 cascade items: force gold numerator/slash/denominator in model-style A-context, measure each step
import json, collections, re, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
held=set(json.load(open(W+'/heldout_groups.json')))
dev=set(d['group_id'] for d in prac.values())-held
def chat_text(sys,user,completion):
    return ('<|im_start|>system\n'+sys+'<|im_end|>\n<|im_start|>user\n'+user
            +'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+completion)
def gold(d): return json.loads(d['gold_response'])
# recover the same 60 frac + 18 int problems as tf5 (stored in tf5_meta vstart tags)
tmeta=json.load(open(W+'/tf5_meta.json'))
frac_ids=[m['id'] for m in tmeta if m['tag']=='vstart_A']
int_ids=[m['id'] for m in tmeta if m['tag']=='vstart_A_int']
print('frac problems',len(frac_ids),'int',len(int_ids))
items=[]
def add(pid,completion,tag,extra=None):
    it={'id':pid,'completion':completion,'tag':tag}
    if extra: it.update(extra)
    items.append(it)
for pid in frac_ids:
    d=prac[pid]; g=gold(d); k0=list(g['answer'])[0]; gv=str(g['answer'][k0])
    pre='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    num,den=gv.split('/')
    add(pid,pre+num[:1],'cas_numstart',{'num':num,'den':den,'key':k0})
    add(pid,pre+num[:max(1,len(num)//2)],'cas_numhalf',{'num':num,'den':den})
    add(pid,pre+num,'cas_numdone',{'num':num,'den':den})
    add(pid,pre+num+'/','cas_slash',{'num':num,'den':den})
    add(pid,pre+num+'/'+den,'cas_den',{'num':num,'den':den})
    add(pid,pre+num+'/'+den+'"','cas_valdone',{'num':num,'den':den})
for pid in int_ids:
    d=prac[pid]; g=gold(d); k0=list(g['answer'])[0]; gv=str(g['answer'][k0])
    pre='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    add(pid,pre+gv,'cas_intdone',{'val':gv})
# boundary needs_clarification: measure '"' vs 'null' at '"key": ' (before value)
random.seed(3)
bnd=[d for d in prac.values() if d['group_id'] in dev and d['view']=='boundary' and gold(d)['status']=='needs_clarification']
random.shuffle(bnd); nb=0
for d in bnd:
    if nb>=30: break
    g=gold(d); miss=[k for k in g['facts'] if g['facts'][k] is None]
    if len(miss)!=1: continue
    km=miss[0]
    pre='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n    "'+km+'": '
    add(d['id'],pre,'fact_nocolon',{'key':km}); nb+=1
print('fact_nocolon',nb)
# also a control: present fact at same position (model should open quote)
nb2=0
for d in bnd:
    if nb2>=15: break
    g=gold(d); pres=[k for k,v in g['facts'].items() if v is not None and not isinstance(v,str)]
    miss=[k for k in g['facts'] if g['facts'][k] is None]
    if len(miss)!=1 or not pres: continue
    kp=pres[0]
    pre='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n    "'+kp+'": '
    add(d['id'],pre,'factpres_nocolon',{'key':kp}); nb2+=1
print('factpres_nocolon',nb2)
json.dump(items,open(W+'/tf6_items.json','w'),ensure_ascii=False)
# token estimate
tot=0
for it in items[:40]:
    d=prac[it['id']]
    t=chat_text(d['prompt'][0]['content'],d['prompt'][-1]['content'],it['completion'])
    tot+=len(tok.encode(t).ids)
avg=tot/40
print('items',len(items),'est tokens',int(avg*len(items)))
print('tags',dict(collections.Counter(i['tag'] for i in items)))
```