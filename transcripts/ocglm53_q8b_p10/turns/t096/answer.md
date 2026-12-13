```python
# BUILD pv2b (A/E/H/F2) and pass-5 tf texts (vstart A/C pairs, facts margins, keypos margins, intpart)
import json, collections, random, os, re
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
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
V={
 'A': lambda u: u,
 'E': lambda u: u.rstrip()+'\nOutput JSON keys in this order: status, facts, explanation, answer.',
 'H': lambda u: u.rstrip()+'\nOutput JSON keys in this order: status, explanation, facts, answer.',
 'C': lambda u: u.rstrip()+'\nEvery numeric value in answer must be an exact rational written as "p/q" (or an integer), never a decimal.',
 'F2':lambda u: u.rstrip()+'\nCompute the result step by step in the explanation field before writing the answer field, and write the same value in the answer field.',
}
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
problems=[];prompts=[];meta=[]
for d in sel:
    u=d['prompt'][-1]['content']
    for v in ['A','E','H','F2']:
        problems.append(d['id']); prompts.append(V[v](u)); meta.append({'id':d['id'],'v':v,'family':d['family'],'status':gold(d)['status'],'lang':d['language'],'view':d['view']})
json.dump(problems,open(W+'/pv2b_problems.json','w')); json.dump(prompts,open(W+'/pv2b_prompts.json','w'),ensure_ascii=False)
json.dump(meta,open(W+'/pv2b_meta.json','w'),ensure_ascii=False)
print('pv2b rows',len(problems))
# ---------------- pass-5 texts ----------------
random.seed(31)
byf=collections.defaultdict(list)
for d in pool:
    if gold(d)['status']=='solved': byf[d['family']].append(d)
tfgroups=[]; intgold=[]
for f in sorted(byf):
    rows=[d for d in byf[f] if any('/' in str(v) for v in gold(d)['answer'].values()) and d['view']!='units']
    random.shuffle(rows); tfgroups+=rows[:10]
    rows2=[d for d in byf[f] if all('/' not in str(v) for v in gold(d)['answer'].values()) and d['view']!='units']
    random.shuffle(rows2); intgold+=rows2[:3]
print('tf-design solved',len(tfgroups),'| int-gold',len(intgold))
texts=[]; tmeta=[]
def add(pid,uv,completion,tag,extra=None):
    d=prac[pid]; u=V[uv](d['prompt'][-1]['content']) if uv else d['prompt'][-1]['content']
    texts.append(chat_text(d['prompt'][0]['content'],u,completion))
    m={'id':pid,'tag':tag}; m.update(extra or {}); tmeta.append(m)
for d in tfgroups:
    k0=list(gold(d)['answer'])[0]; gv=str(gold(d)['answer'][k0])
    comp='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    add(d['id'],'A',comp,'vstart_A',{'key':k0,'goldval':gv}); add(d['id'],'C',comp,'vstart_C',{'key':k0,'goldval':gv})
for d in intgold:
    k0=list(gold(d)['answer'])[0]; gv=str(gold(d)['answer'][k0])
    comp='{\n  "status": "solved",\n  "answer": {\n    "'+k0+'": "'
    add(d['id'],'A',comp,'vstart_A_int',{'key':k0,'goldval':gv}); add(d['id'],'C',comp,'vstart_C_int',{'key':k0,'goldval':gv})
bnd=[d for d in pool if d['view']=='boundary' and gold(d)['status']=='needs_clarification']
random.shuffle(bnd); nm=0
for d in bnd:
    if nm>=22: break
    g=gold(d); miss=[k for k in g['facts'] if g['facts'][k] is None]
    if len(miss)!=1: continue
    comp='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n    "'+miss[0]+'": "'
    add(d['id'],None,comp,'fact_missing',{'key':miss[0]}); nm+=1
print('fact_missing',nm)
npres=0
for r in g1:
    if npres>=22: break
    d=prac[r['id']]
    if r['view']=='boundary' or r['expected_status']!='solved': continue
    t=r['response']; m=None
    try: m=json.loads(t[t.find('{'):t.rfind('}')+1])
    except: continue
    f=m.get('facts')
    if not isinstance(f,dict): continue
    ks=[k for k,v in f.items() if isinstance(v,str) and v.isdigit()]
    if not ks: continue
    k=ks[0]; i=t.find('"'+k+'": "')
    if i<0: continue
    comp=t[:i+len(k)+4]
    if not comp.endswith('": "'): continue
    add(d['id'],None,comp,'fact_present',{'key':k}); npres+=1
print('fact_present',npres)
for d in tfgroups[:20]:
    comp='{\n  "status": "solved",\n  "'
    add(d['id'],'A',comp,'keypos_A'); add(d['id'],'E',comp,'keypos_E'); add(d['id'],'H',comp,'keypos_H')
nip=0
for r in g1:
    if nip>=30: break
    if r['expected_status']!='solved' or r['failure']!='wrong_answer': continue
    t=r['response']; m=None
    try: m=json.loads(t[t.find('{'):t.rfind('}')+1])
    except: continue
    a=m.get('answer')
    if not isinstance(a,dict) or len(a)!=1: continue
    k,v=list(a.items())[0]; v=str(v)
    if not re.fullmatch(r'\d+\.\d+',v): continue
    i=t.find('"'+k+'": "')+len(k)+4
    if i<5 or t[i:i+len(v.split('.')[0])]!=v.split('.')[0]: continue
    add(r['id'],None,t[:i+len(v.split('.')[0])],'intpart',{'dec':v}); nip+=1
nnum=0
for r in g1:
    if nnum>=20: break
    if r['family'] not in ('rate','affine'): continue
    t=r['response']; mm=re.search(r'= \d{3,}',t)
    if not mm: continue
    j=mm.end()
    if j<len(t) and t[j] in '0123456789': continue
    add(r['id'],None,t[:j],'num_done',{'frag':mm.group(0)}); nnum+=1
# explanation text positions (mid-sentence numbers) for FPR check: reuse tf1 intpart/expl
for d in tfgroups[:15]:
    e=gold(d)['explanation'][:28]
    comp='{\n  "status": "solved",\n  "answer": {},\n  "facts": {},\n  "explanation": "'+e
    add(d['id'],None,comp,'expl_mid',{'e':e})
nko=0
for r in g1:
    if nko>=15: break
    if r['expected_status']!='solved': continue
    t=r['response']
    m2=re.search(r'"(x|speed_kmh|hours|mean)": "\d+[/.]?\d*',t)
    if not m2: continue
    # position right AFTER the digits of the first number in explanation (FPR probe)
    mm=re.search(r'(\d+|\d+\.\d+|\d+/\d+)',t[m2.end():])
    if not mm: continue
    j=m2.end()+mm.end()
    add(r['id'],None,t[:j],'expl_num2',{'frag':mm.group(0)}); nko+=1
print('intpart',nip,'num_done',nnum,'expl_mid',15,'expl_num2',nko)
json.dump(texts,open(W+'/tf5_texts.json','w'),ensure_ascii=False)
json.dump(tmeta,open(W+'/tf5_meta.json','w'),ensure_ascii=False)
lens=[len(tok.encode(t).ids) for t in texts]
print('pass-5 texts',len(texts),'token total',sum(lens),'max',max(lens))
print('tags',dict(collections.Counter(m['tag'] for m in tmeta)))
json.dump({'groups_used':sorted(set(prac[m['id']]['group_id'] for m in tmeta))},open(W+'/tf5_groups.json','w'))
```