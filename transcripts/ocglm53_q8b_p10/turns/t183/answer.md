```python
# Anatomy of variant responses (gen_3 A-D, gen_4 A/E/H/F2) on solved rows: does reordering/CoT instruction fix answer format & value?
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def to_rat(v):
    try:
        s=str(v).strip().replace(' ','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None

def anatomy(gen_file, meta_file):
    rs=[json.loads(l) for l in open(W+'/'+gen_file)]
    m=json.load(open(W+'/'+meta_file))
    occ=collections.defaultdict(int); key2v={}
    for x in m:
        k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
    occ2=collections.defaultdict(int)
    out=collections.defaultdict(lambda: collections.Counter())
    samples=collections.defaultdict(list)
    for r in rs:
        k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; v=key2v[k]
        gold=json.loads(byid[r['id']]['gold_response'])
        if gold['status']!='solved': continue
        out[v]['n']+=1
        if r['correct'] in (True,'True'): out[v]['correct']+=1
        out[v]['tokens']+=r['completion_tokens']
        try: mm=json.loads(r['response']); ma=mm.get('answer')
        except Exception: out[v]['unparseable']+=1; continue
        ex=str(mm.get('explanation',''))
        gv=list(gold['answer'].values())[0]
        hasfrac = any(to_rat(f'{a}/{b}')==to_rat(gv) for a,b in re.findall(r'(\d+)\s*/\s*(\d+)',ex)) if '/' in gv else (str(to_rat(gv)) in ex)
        out[v]['expl_has_goldval']+= hasfrac
        if isinstance(ma,dict) and ma:
            mv=list(ma.values())[0]; s=str(mv)
            if re.fullmatch(r'-?\d+',s): out[v]['ans_int']+=1
            elif re.fullmatch(r'-?\d+/\d+',s): out[v]['ans_frac']+=1
            elif re.fullmatch(r'-?\d*\.\d+',s): out[v]['ans_dec']+=1
            else: out[v]['ans_other']+=1
            if to_rat(mv)==to_rat(gv): out[v]['ans_val_correct']+=1
        else: out[v]['ans_missing']+=1
        if v in ('D','H','E') and len(samples[v])<2 and gold['status']=='solved':
            samples[v].append(r['response'][:420])
    return out, samples

o3,s3=anatomy('gen_3.jsonl','pv_meta.json')
o4,s4=anatomy('gen_4.jsonl','pv2b_meta.json')
for name,o in [('gen_3',o3),('gen_4',o4)]:
    print('=====',name)
    for v in sorted(o):
        c=o[v]; n=c['n']
        print(f"  {v}: n={n} correct={c['correct']} ({c['correct']/n:.2f}) | ans frac/int/dec/other/missing={c['ans_frac']}/{c['ans_int']}/{c['ans_dec']}/{c['ans_other']}/{c['ans_missing']} | val_ok={c['ans_val_correct']} | expl_has_gold={c['expl_has_goldval']} | mean_tok={c['tokens']/n:.0f}")
print('\n== sample D responses:')
for s in s3.get('D',[]): print(s,'\n---')
print('== sample H responses:')
for s in s4.get('H',[]): print(s,'\n---')
# full instruction lines for variants
import itertools
pvps=json.load(open(W+'/pv_prompts.json')); pvm=json.load(open(W+'/pv_meta.json'))
seen=set()
for p,x in zip(pvps,pvm):
    if x['v'] not in seen:
        seen.add(x['v']); print('VARIANT',x['v'],'prompt tail:',repr(p[-200:]))
pvps=json.load(open(W+'/pv2b_prompts.json')); pvm=json.load(open(W+'/pv2b_meta.json'))
seen=set()
for p,x in zip(pvps,pvm):
    if x['v'] not in seen:
        seen.add(x['v']); print('VARIANT',x['v'],'prompt tail:',repr(p[-220:]))
```