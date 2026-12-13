```python
# MINE existing forward data: (1) fwd_5 pre-quote contest for missing facts; (2) vstart plan analysis (copy-form vs quotient);
# (3) builder code for chat texts; (4) gen_1 correct-row answer forms; (5) languages that write null correctly
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def dec(x): return tok.decode([int(x)])
def ntoks(d):
    m=json.load(open(d+'/meta.json')); s=m['n_tokens']
    return [int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti5=np.load(W+'/fwd_5/topk_ids.npy',mmap_mode='r'); tl5=np.load(W+'/fwd_5/topk_logprobs.npy',mmap_mode='r')
nl5=ntoks(W+'/fwd_5')
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
NULL=tok.encode('null')[0]; print('null id',NULL, repr(tok.decode([NULL])), 'n_enc',len(tok.encode('null')))
# what is the quote token? tail ends with '"' -> last token
q=tok.encode('"'); print('quote encode',q)
# (1) pre-quote contest at t=n-2 for fact_missing rows
fm=[i for i,x in enumerate(tf5m) if x['tag']=='fact_missing']
stats=collections.Counter(); gaps=[]
for i in fm:
    t=nl5[i]-2
    ids=ti5[i,t,:]; lg=tl5[i,t,:]
    tok0=dec(ids[0])
    lj={dec(ids[j]):float(lg[j]) for j in range(20)}
    ln=lj.get('null',-99); lq=lj.get('"',-99)
    stats[tok0]+=1; gaps.append((ln-lq, ln, lq, tf5m[i].get('id')))
print('fact_missing top1 at pre-quote:',stats.most_common(8))
print('gap null-quote: median %.2f  min %.2f max %.2f'%(np.median([g[0] for g in gaps]),min(g[0] for g in gaps),max(g[0] for g in gaps)))
print('sample gaps:',[(round(g[0],2),round(g[1],2),round(g[2],2)) for g in gaps[:10]])
# (2) vstart plan: top-1 digit vs numerator[0] vs quotient int[0]
def gold_of(x):
    r=byid.get(x.get('id'))
    return json.loads(r['gold_response']) if r else None
for tag in ['vstart_A','vstart_C']:
    res=collections.Counter()
    for i in [j for j,x in enumerate(tf5m) if x['tag']==tag]:
        g=gold_of(tf5m[i])
        if not g or g['status']!='solved': continue
        gv=str(list(g['answer'].values())[0])
        f=Fraction(gv); num=str(f.numerator); qi=str(int(f)) if f>0 else ''
        t=nl5[i]-1; ids=ti5[i,t,:]; lg=tl5[i,t,:]
        top=dec(ids[0])
        if num.startswith(top): res['top1=numerator']+=1
        elif qi and qi.startswith(top): res['top1=quotient_int']+=1
        else: res['top1=other:'+top]+=1
    print(tag, res.most_common(8))
# (3) builder code
import os
print('=== builder code 88 ===')
print(open(f'{W}/.kq/code_88.py').read()[:1500])
# (4) gen_1 correct-row answer forms by family
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
forms=collections.defaultdict(collections.Counter)
for r in g1:
    if r['expected_status']!='solved' or r['correct'] not in (True,'True'): continue
    try: mv=list(json.loads(r['response'])['answer'].values())[0]
    except Exception: continue
    s=str(mv); f='int' if re.fullmatch(r'-?\d+',s) else ('frac' if re.fullmatch(r'-?\d+/\d+',s) else 'dec')
    forms[r['family']][f]+=1
print('correct-row answer forms:',{k:dict(v) for k,v in forms.items()})
# (5) languages writing null correctly on needs rows
lang=collections.Counter()
for r in g1:
    if r['expected_status']!='needs_clarification': continue
    try: mf=json.loads(r['response'])['facts']
    except Exception: continue
    vals=[v for v in mf.values() if v is None]
    lang[(r['language'], len(vals)>0, r['correct'] in (True,'True'))]+=1
print('needs rows by (lang, wrote_null, correct):',sorted(lang.items(),key=str)[:30])
```