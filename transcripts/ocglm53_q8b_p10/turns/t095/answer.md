I've fully recovered the session state. Now I'll execute my plan: (1) rebuild the prompt-variant experiment (pv2b) to isolate order-vs-instruction effects, (2) build the teacher-forced probe texts for edit design (value-start margins, A/C plan direction, key-position margins).```python
# BUILD pv2b (A/E/H/F2 x 112 problems) for pass 4, and pass-5 teacher-forced texts (value-start margins,
# A/C fraction-plan direction, facts null-vs-? margins, keypos margins). First verify manual chat template.
import json, collections, random, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
held=set(json.load(open(W+'/heldout_groups.json')).read() and json.load(open(W+'/heldout_groups.json')))
items1=json.load(open(W+'/tf1_items.json'))
fmeta=json.load(open(W+'/fwd_2/meta.json')); ntok=fmeta['n_tokens']
def chat_text(sys,user,completion):
    return ('<|im_start|>system\n'+sys+'<|im_end|>\n<|im_start|>user\n'+user
            +'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+completion)
# verify against fwd_2 on literal-completion items
ok=0; bad=[]
for it,mn in zip(items1,fmeta['items'] if 'items' in fmeta else [None]*len(items1)):
    pass
# fwd_2 meta may not store items; verify by matching lengths for literal items using stored n_tokens order
n_check=0
for i,it in enumerate(items1):
    if it['completion']=='gold': continue
    p=prac[it['id']]; t=chat_text(p['prompt'][0]['content'],p['prompt'][-1]['content'],it['completion'])
    L=len(tok.encode(t).ids)
    if L==ntok[i]: ok+=1
    else: bad.append((i,it['tag'][:20],L,ntok[i]))
    n_check+=1
    if n_check>=40: break
print('template verify: ok',ok,'of',n_check,'bad',bad[:5])
```</think></think>```output
template verify: ok 40 of 40 bad []
```
<T><0.0s>

The template is verified. Now build pv2b and the pass-5 texts.```python
# BUILD pv2b (A/E/H/F2) and pass-5 tf texts (vstart A/C pairs, facts margins, keypos margins, intpart)
import json, collections, random, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
held=set(json.load(open(W+'/heldout_groups.json')))
allg=set(d['group_id'] for d in prac.values())
dev=allg-held
def chat_text(sys,user,completion):
    return ('<|im_start|>system\n'+sys+'<|im_end|>\n<|im_start|>user\n'+user
            +'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+completion)
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
g1byid={r['id']:r for r in g1}
def gold(d): return json.loads(d['gold_response'])
# ---------------- pv2b ----------------
random.seed(23)
pool=[d for d in prac.values() if d['group_id'] in dev and d['view']!='units']
bys=collections.defaultdict(list)
for d in pool: bys[(d['family'],gold(d)['status'])].append(d)
sel=[]
for k in sorted(bys):
    fam,st=k; rows=bys[k]; random.shuffle(rows)
    sel += rows[:10] if st=='solved' else rows[:9]
print('pv2b problems',len(sel),'statuses',dict(collections.Counter(gold(d)['status'] for d in sel)))
V={
 'A': lambda u: u,
 'E': lambda u: u.rstrip()+'\nOutput JSON keys in this order: status, facts, explanation, answer.',
 'H': lambda u: u.rstrip()+'\nOutput JSON keys in this order: status, explanation, facts, answer.',
 'F2':lambda u: u.rstrip()+'\nCompute the result step by step in the explanation field before writing the answer field, and write the same value in the answer field.',
}
problems=[];prompts=[];meta=[]
for d in sel:
    u=d['prompt'][-1]['content']
    for v in 'A E H F2'.split():
        problems.append(d['id']); prompts.append(V[v](u)); meta.append({'id':d['id'],'v':v,'family':d['family'],'status':gold(d)['status'],'lang':d['language'],'view':d['view']})
json.dump(problems,open(W+'/pv2b_problems.json','w'))
json.dump(prompts,open(W+'/pv2b_prompts.json','w'),ensure_ascii=False)
json.dump(meta,open(W+'/pv2b_meta.json','w'),ensure_ascii=False)
print('pv2b rows',len(problems))
# ---------------- pass-5 texts ----------------
random.seed(31)
# tf-design groups: 60 solved (10/family, frac-gold preferred, varied views/langs) + 15 int-gold
tfgroups=[]
byf=collections.defaultdict(list)
for d in pool:
    if gold(d)['status']=='solved': byf[d['family']].append(d)
for f in sorted(byf):
    rows=[d for d in byf[f] if any('/' in str(v) for v in gold(d)['answer'].values())]
    rows=[d for d in rows if d['view']!='units']
    random.shuffle(rows); tfgroups+=rows[:10]
intgold=[]
for f in sorted(byf):
    rows=[d for d in byf[f] if all('/' not in str(v) for v in gold(d)['answer'].values()) and d['view']!='units']
    random.shuffle(rows); intgold+=rows[:3]
print('tf-design solved problems',len(tfgroups),'| int-gold',len(intgold))
texts=[]; tmeta=[]
def add(pid,uservariant,completion,tag,extra=None):
    d=prac[pid]; u=V[uservariant](d['prompt'][-1]['content']) if uservariant else d['prompt'][-1]['content']
    texts.append(chat_text(d['prompt'][0]['content'],u,completion))
    m={'id':pid,'tag':tag}; m.update(extra or {}); tmeta.append(m)
# 1) vstart A/C pairs on tfgroups (frac-gold)
for d in tfgroups:
    k0=list(gold(d)['answer'])[0]
    comp='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    gv=str(gold(d)['answer'][k0])
    add(d['id'],'A',comp,'vstart_A',{'key':k0,'goldval':gv})
    add(d['id'],'C',comp,'vstart_C',{'key':k0,'goldval':gv})
# 2) vstart A/C on int-gold
for d in intgold:
    k0=list(gold(d)['answer'])[0]
    comp='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    add(d['id'],'A',comp,'vstart_A_int',{'key':k0,'goldval':str(gold(d)['answer'][k0])})
    add(d['id'],'C',comp,'vstart_C_int',{'key':k0,'goldval':str(gold(d)['answer'][k0])})
# 3) facts margins: missing (boundary needs_clarification, ? written by model) and present
bnd=[d for d in pool if d['view']=='boundary' and gold(d)['status']=='needs_clarification']
random.shuffle(bnd)
n_missing=0
for d in bnd:
    if n_missing>=22: break
    g=gold(d); fk=list(g['facts']); # find the key that is None in gold
    miss=[k for k in fk if g['facts'][k] is None]
    if len(miss)!=1: continue
    km=miss[0]
    comp='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n    "'+km+'": "'
    add(d['id'],None,comp,'fact_missing',{'key':km})
    n_missing+=1
print('fact_missing texts',n_missing)
# present-facts: use model's own gen_1 response prefix up to a facts value start
n_pres=0
for r in g1:
    if n_pres>=22: break
    d=prac[r['id']]
    if r['view']=='boundary' or r['expected_status']!='solved': continue
    t=r['response']; m=None
    try: m=json.loads(t[t.find('{'):t.rfind('}')+1])
    except: continue
    f=m.get('facts')
    if not isinstance(f,dict): continue
    ks=[k for k,v in f.items() if isinstance(v,str) and v.isdigit()]
    if not ks: continue
    k=ks[0]
    i=t.find('"'+k+'": "')
    if i<0: continue
    cut=i+len(k)+4
    if t[cut-2:cut]!': "' and t[cut-1]!='"': pass
    # ensure the completion ends with '": "'
    comp=t[:cut]
    if not comp.endswith('": "'): continue
    add(d['id'],None,comp,'fact_present',{'key':k})
    n_pres+=1
print('fact_present texts',n_pres)
# 4) keypos margins under A / E / H
for d in tfgroups:
    comp='{\n  "status": "solved",\n  "'
    add(d['id'],'A',comp,'keypos_A')
    add(d['id'],'E',comp,'keypos_E')
    add(d['id'],'H',comp,'keypos_H')
# 5) intpart positions from gen_1 decimal answers
n_ip=0
for r in g1:
    if n_ip>=30: break
    if r['expected_status']!='solved' or r['failure']!='