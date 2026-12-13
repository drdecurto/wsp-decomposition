```python
# Pre-pass-6 analysis: (1) does the p/q instruction (variant C) flip format or value? (2) exact-decimal acceptance;
# (3) vstart margins for the fraction-plan dose; then decide pass-6 contents.
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={}
for l in open(P):
    r=json.loads(l); prac[r['id']]=r
def gold(d): return json.loads(d['gold_response'])
def attach(gen_file, meta_file):
    rs=[json.loads(l) for l in open(W+'/'+gen_file)]
    m=json.load(open(W+'/'+meta_file))
    occ=collections.defaultdict(int); key2v={}
    for x in m:
        k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
    occ2=collections.defaultdict(int)
    for r in rs:
        k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; r['v']=key2v.get(k,'?')
    return rs
g3=attach('gen_3.jsonl','pv_meta.json')
def to_rat(v):
    try:
        s=str(v).strip().replace(' ','').replace(',','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None
# (1) A vs C on solved rows: form and value-right
for v in ['A','C','D']:
    rows=[r for r in g3 if r['v']==v and r['expected_status']=='solved']
    stat=collections.Counter()
    for r in rows:
        g=gold(prac[r['id']]); gv=list(g['answer'].values())[0]; gr=to_rat(gv)
        try: mv=list(json.loads(r['response'])['answer'].values())[0]
        except Exception: stat['unparse']+=1; continue
        s=str(mv); form='int' if re.fullmatch(r'-?\d+',s) else ('frac' if re.fullmatch(r'-?\d+/\d+',s) else ('dec' if re.fullmatch(r'-?\d*\.\d+',s) else 'other'))
        mr=to_rat(mv)
        val_right = (gr is not None and mr is not None and gr==mr)
        stat[(form, val_right)]+=1
    print('variant',v,'n',len(rows),dict(stat))
# (2) intgold:decimalfmt examples from gen_1
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
n=0
for r in g1:
    if r['expected_status']!='solved' or r['failure']!='wrong_answer': continue
    g=gold(prac[r['id']]); gv=str(list(g['answer'].values())[0])
    if '/' in gv: continue
    try: mv=str(list(json.loads(r['response'])['answer'].values())[0])
    except Exception: continue
    if re.fullmatch(r'-?\d*\.\d+',mv) and to_rat(mv) is not None and to_rat(mv)==to_rat(gv):
        print('EXACT-DECIMAL-REJECTED? gold',gv,'model',mv,'fam',r['family']); n+=1
        if n>=6: break
print('exact-decimal-rejected count shown',n)
# (3) vstart margins from fwd_5
F=W+'/fwd_5'
texts=json.load(open(W+'/tf5_texts.json')); tmeta=json.load(open(W+'/tf5_meta.json'))
m5=json.load(open(F+'/meta.json')); s=m5['n_tokens']
nl=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
tki=np.load(F+'/topk_ids.npy',mmap_mode='r'); tkl=np.load(F+'/topk_logprobs.npy',mmap_mode='r')
def dec(x): return tok.decode([int(x)])
for tag in ['vstart_A','vstart_C']:
    gaps=[]; tops=[]
    for i,x in enumerate(tmeta):
        if x['tag']!=tag: continue
        g=gold(prac[x['id']])
        if g['status']!='solved': continue
        gv=str(list(g['answer'].values())[0]); f=Fraction(gv)
        numd=str(f.numerator)[0]
        p=nl[i]-1; ids=tki[i,p,:]; lg=tkl[i,p,:]
        d={dec(ids[k]):float(lg[k]) for k in range(20)}
        lnum=max([d.get(numd+q,-99) for q in ['','0','"' ][:1]]+[-99])
        lnum=d.get(numd,-99)
        ltop=float(lg[0])
        gaps.append(lnum-ltop); tops.append((dec(ids[0]),numd,round(lnum,2),round(ltop,2),x['id'][:6]))
    gaps=np.array(gaps)
    print(tag,'n',len(gaps),'lp(numdig)-lp(top1): mean %.2f median %.2f  frac<=0: %.2f  in(-4,0): %.2f'%(gaps.mean(),np.median(gaps),(gaps<=0).mean(),((gaps>-4)&(gaps<=0)).mean()))
    print('  sample:',tops[:8])
```