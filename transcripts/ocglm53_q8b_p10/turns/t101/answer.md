Now I understand the mechanism precisely: with answer-first order the model must *compute* the decimal on the fly (hard); with explanation-first it writes the exact fraction symbolically (easy copy). And the format instruction switches the plan from "compute decimal" to "copy numerator/denominator". Both effects are prompt-level causal (+5-12pp order, +7pp format, +27pp combined). Now I'll build the remaining probe texts for the teacher-forced measurement pass (margins + activations for gate design).```python
# ADD probe texts: intans_done, after_den, vstart2, statusval, keypos4_E, extra keypos_A; then save tf5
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
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
pvm=json.load(open(W+'/pv2b_meta.json'))
for r,m in zip(g4,pvm): r['v']=m['v']
def gold(d): return json.loads(d['gold_response'])
# 1) intans_done: int answer value complete (quote should follow)
n=0
for r in g1:
    if n>=15: break
    if r['expected_status']!='solved': continue
    g=json.loads(prac[r['id']]['gold_response'])
    if not all(re.fullmatch(r'\d+',str(v)) for v in g['answer'].values()): continue
    t=r['response']; mm=re.search(r'"\s*:\s*"?(\d+)"?',t)
    if not mm: continue
    cut=mm.start(1)+len(mm.group(1))
    add(r['id'],t[:cut],'intans_done',{'val':mm.group(1)}); n+=1
print('intans_done',n)
# 2) after_den: slash answers from gen_3 (variant C) — after denominator
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
pv3=json.load(open(W+'/pv_meta.json'))
for r,m in zip(g3,pv3): r['v']=m['v']
n=0
for r in g3:
    if n>=12: break
    if r['v'] not in ('C','D'): continue
    t=r['response']; mm=re.search(r':\s*"(\d+)/(\d+)"',t)
    if not mm: continue
    cut=mm.end(2)
    add(r['id'],t[:cut],'after_den',{'frac':mm.group(0)[2:-1]}); n+=1
print('after_den',n)
# 3) vstart2_A: 2nd/3rd answer value start from gen_1 (multi-key answers)
n=0
for r in g1:
    if n>=10: break
    g=json.loads(prac[r['id']]['gold_response'])
    if len(g['answer'])<2: continue
    t=r['response']; am=re.search(r'"answer"\s*:\s*\{',t)
    if not am: continue
    # find the 2nd key inside answer object
    kms=list(re.finditer(r'"(\w+)"\s*:\s*"?',t[am.end():am.end()+200]))
    if len(kms)<2: continue
    k2=kms[1]
    if k2.group(0).endswith('"'): cut=am.end()+k2.end()
    else: cut=am.end()+k2.end()
    if not t[:cut].endswith('"'): continue
    add(r['id'],t[:cut],'vstart2_A',{'key':k2.group(1)}); n+=1
print('vstart2_A',n)
# 4) statusval: after '"status": "'
n=0
random.seed(5)
for r in random.sample(g1,120):
    if n>=12: break
    t=r['response']; sm=re.search(r'"status"\s*:\s*"',t)
    if not sm: continue
    add(r['id'],t[:sm.end()],'statusval',{}); n+=1
print('statusval',n)
# 5) keypos4_E: 4th key position in E-order responses (answer expected; must NOT flip)
n=0
for r in g4:
    if n>=12: break
    if r['v']!='E': continue
    t=r['response']
    # 4th key = 'answer' after explanation: find '"explanation": "..."' then '\n  "'
    em=re.search(r'"explanation"\s*:\s*"[^"]*"',t)
    if not em: continue
    km=re.search(r'\n\s+"',t[em.end():em.end()+30])
    if not km: continue
    cut=em.end()+km.end()
    add(r['id'],t[:cut],'keypos4_E',{}); n+=1
print('keypos4_E',n)
# 6) extra keypos_A (2nd key in A-mode) -> total 30
n=0
for r in g1:
    if n>=10: break
    t=r['response']; sm=re.search(r'"status"\s*:\s*"[a-z_]+"',t)
    if not sm: continue
    km=re.search(r'\n\s+"',t[sm.end():sm.end()+30])
    if not km: continue
    cut=sm.end()+km.end()
    add(r['id'],t[:cut],'keypos_A2',{}); n+=1
print('keypos_A2',n)
# 7) a few expl fraction positions: after numerator in explanation (where '/' is correct)
n=0
for r in g3:
    if n>=10: break
    if r['v'] not in ('C','D'): continue
    t=r['response']; em=re.search(r'"explanation"\s*:\s*"([^"]*)"',t)
    if not em: continue
    fm=re.search(r'(\d+)/',em.group(1))
    if not fm: continue
    cut=em.start(1)+fm.end(1)
    add(r['id'],t[:cut],'expl_after_num',{'frag':fm.group(0)}); n+=1
print('expl_after_num',n)
json.dump(texts,open(W+'/tf5_texts.json','w'),ensure_ascii=False)
json.dump(tmeta,open(W+'/tf5_meta.json','w'),ensure_ascii=False)
lens=[len(tok.encode(t).ids) for t in texts]
print('FINAL pass-5 texts',len(texts),'token total',sum(lens),'max',max(lens))
print('tags',dict(collections.Counter(m['tag'] for m in tmeta)))
```