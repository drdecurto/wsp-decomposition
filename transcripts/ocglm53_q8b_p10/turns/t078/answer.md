```python
# fwd_2 decision analysis (free): intpart '.'/'/'/'"' margins, firstkey 'answer' vs
# 'explanation'/'facts' margins, facts-null margins; logit-lens across saved layers via lm_head rows;
# then write pass-4 prompt-variant files (E order-only / H explanation-first / G compute+order / F2 compute-only).
import json, collections, numpy as np, torch
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
t1=json.loads(open(W+'/tf1_items.json').read())
def build(pid, completion):
    pr=P[pid]['prompt']
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in pr)+'<|im_start|>assistant\n<think>\n\n</think>\n\n'
    c=completion if completion!='gold' else P[pid]['gold_response']
    return s+c+'<|im_end|>'
texts=[build(it['id'], it.get('completion','gold')) for it in t1]
ids_list=[tok.encode(t).ids for t in texts]
top_ids=np.load(W+'/fwd_2/topk_ids.npy'); top_lp=np.load(W+'/fwd_2/topk_logprobs.npy')
ntok=[len(x) for x in ids_list]
def tid(s):
    e=tok.encode(s).ids
    return e[0] if len(e)==1 else None
SL,DT,NL,AN,EX,FA=[tid(s) for s in ['/','.','null','answer','explanation','facts']]
print('token ids: / %s, . %s, null %s, answer %s, explanation %s, facts %s' % (SL,DT,NL,AN,EX,FA))
# ---- intpart decision ----
stat=collections.Counter(); margins=[]
for i,it in enumerate(t1):
    tag=str(it.get('tag')).split('|')[0]
    if tag!='intpart': continue
    n=ntok[i]; row=top_ids[i,n-1]; rl=top_lp[i,n-1]
    tops=[tok.decode([int(x)]) for x in row[:6]]
    ga=(json.loads(P[it['id']]['gold_response']).get('answer') or {})
    gf='frac' if any('/' in str(v) for v in ga.values()) else 'int'
    d=dict((tok.decode([int(x)]), float(rl[j])) for j,x in enumerate(row))
    top1=tops[0]
    stat[(gf,top1)]+=1
    if top1=='.' and '/' in d: margins.append((gf, d['.']-d['/'], d.get('"', d.get('"\n', None))))
    elif top1=='.' : margins.append((gf, d['.']-99, None))
print('intpart: (goldfmt, top1next):', dict(stat))
mm=[m for m in margins]
print('intpart margins lp(./top1)-lp(/) when top1=".": n=%d | median %.2f | p25 %.2f | p75 %.2f | frac-gold only: %s' % (
    len(mm), float(np.median([m[1] for m in mm])), float(np.percentile([m[1] for m in mm],25)), float(np.percentile([m[1] for m in mm],75)),
    {q: round(float(np.median([m[1] for m in mm if m[0]==q])),2) for q in ['frac','int']}))
# ---- firstkey decision inside gold texts ----
km=collections.Counter(); kmarg=[]
for i,it in enumerate(t1):
    tag=str(it.get('tag')).split('|')[0]
    if tag!='gold': continue
    ids=ids_list[i]
    # find 'answer' token after completion start; completion starts after think block
    try: j=ids.index(AN)
    except ValueError: continue
    t=j-1
    row=top_ids[i,t]; rl=top_lp[i,t]
    d=dict((tok.decode([int(x)]), float(rl[k])) for k,x in enumerate(row))
    top1=tok.decode([int(row[0])])
    km[top1]+=1
    if 'answer' in d and 'explanation' in d: kmarg.append(d['answer']-d['explanation'])
    elif 'answer' in d: kmarg.append(d['answer']-(-20 if 'explanation' not in d else d['explanation']))
print('firstkey top1 (in gold texts):', dict(km))
print('firstkey margin lp(answer)-lp(explanation): n=%d median %.2f min %.2f max %.2f' % (len(kmarg), float(np.median(kmarg)), min(kmarg), max(kmarg)))
# ---- facts null positions ----
nm=collections.Counter(); nmarg=[]
for i,it in enumerate(t1):
    if str(it.get('tag')).split('|')[0]!='gold': continue
    gf=json.loads(P[it['id']]['gold_response']).get('facts') or {}
    if not any(v is None for v in gf.values()): continue
    ids=ids_list[i]
    for j,x in enumerate(ids):
        if x==NL:
            t=j-1; row=top_ids[i,t]; rl=top_lp[i,t]
            d=dict((tok.decode([int(y)]), float(rl[k])) for k,y in enumerate(row))
            top1=tok.decode([int(row[0])])
            nm[(top1, 'null' in d)]+=1
            if 'null' in d: nmarg.append(d[top1]-d['null'])
            break
print('facts-null: (top1, null-in-top20):', dict(nm))
if nmarg: print('null margin lp(top1)-lp(null): n=%d median %.2f' % (len(nmarg), float(np.median(nmarg))))
# ---- logit lens across layers at intpart positions ----
U=load('lm_head.weight').numpy()
def row(t): return U[t]
d_sd=row(SL)-row(DT); d_ae=row(EX)-row(AN)
def rms(v): return float(np.sqrt(np.mean(v*v)))
lens=[]
for L in [10,16,20,24,28,32,36]:
    H=np.load(W+'/fwd_2/hidden_L%d.npy'%L)
    ii=[i for i,it in enumerate(t1) if str(it.get('tag')).split('|')[0]=='intpart']
    gi=[i for i,it in enumerate(t1) if str(it.get('tag')).split('|')[0]=='gold']
    m_int=np.mean([H[i] for i in ii],0); m_g=np.mean([H[i] for i in gi],0)
    pm=[(H[i]/rms(H[i]))@d_sd for i in ii]
    lens.append((L, float(np.median(pm)), float(np.linalg.norm(m_int-m_g))))
print('logit-lens at intpart positions (layer, median proj on u[/]-u[.], ||mean_int-mean_gold||):')
for x in lens: print('  L%-3d proj %8.3f  sep %.1f' % x)
# ---- write pass-4 prompt variant files ----
pv=json.loads(open(W+'/pv_meta.json').read())
sel_ids=[]; seen=set()
for m in pv:
    if m['id'] not in seen: seen.add(m['id']); sel_ids.append(m['id'])
sel=[P[i] for i in sel_ids]
print('pass-4 problems:', len(sel), collections.Counter(json.loads(d['gold_response'])['status'] for d in sel))
V={
 'E':'\nOutput JSON keys in this order: status, facts, explanation, answer.',
 'H':'\nOutput JSON keys in this order: status, explanation, facts, answer.',
 'G':'\nFirst compute the result in the explanation field, then copy that exact value into the answer field. Output JSON keys in this order: status, facts, explanation, answer.',
 'F2':'\nCompute the result step by step in the explanation field before writing the answer field, and write the same value in the answer field.',
}
problems=[]; prompts=[]; meta=[]
for d in sel:
    u=d['prompt'][-1]['content']; st=json.loads(d['gold_response'])['status']
    vs=['E','H','G','F2'] if st=='solved' else ['E','H']
    for v in vs:
        problems.append(d['id']); prompts.append(u.rstrip()+V[v]); meta.append({'id':d['id'],'v':v,'family':d['family'],'status':st,'lang':d['language'],'view':d['view']})
json.dump(problems, open(W+'/pv2_problems.json','w'))
json.dump(prompts, open(W+'/pv2_prompts.json','w'), ensure_ascii=False)
json.dump(meta, open(W+'/pv2_meta.json','w'), ensure_ascii=False)
print('pass-4 rows:', len(problems))
```