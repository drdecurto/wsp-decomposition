```python
# Reconstruct earlier experiments: check what gen_3/gen_4 tested and analyze wrong_answer subtypes in gen_1
import json, numpy as np, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}

# check correspondence of gen_3/gen_4 ids to pv files
pv=json.load(open(W+'/pv_problems.json')); pv2=json.load(open(W+'/pv2_problems.json')); pv2b=json.load(open(W+'/pv2b_problems.json'))
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
print('pv',len(pv),'pv2',len(pv2),'pv2b',len(pv2b))
print('gen3 ids == pv2?', [r['id'] for r in g3[:6]], pv2[:6])
print('gen4 ids == pv2b?', [r['id'] for r in g4[:6]], pv2b[:6])
print('gen4 langs/views sample:', [(r['language'],r['view'],r['expected_status']) for r in g4[:8]])

def parse_val(v):
    try:
        if isinstance(v,str):
            if '/' in v:
                a,b=v.split('/'); return Fraction(a.strip())/Fraction(b.strip())
            return Fraction(v.strip())
        return Fraction(v)
    except Exception: return None

def subtype(genset):
    out=collections.Counter()
    for r in genset:
        if r['failure']!='wrong_answer': continue
        gold=byid[r['id']]['gold_response']
        try: gj=json.loads(gold); mj=json.loads(r['response'])
        except Exception: out['unparseable']+=1; continue
        ga=gj.get('answer'); ma=mj.get('answer')
        if not isinstance(ma,dict) or ma is None: out['answer_not_dict']+=1; continue
        if set(ga.keys())!=set(ma.keys()): out['answer_keys_diff']+=1; continue
        gv=parse_val(list(ga.values())[0]); mv=parse_val(list(ma.values())[0])
        if gv is None or mv is None: out['parse_fail']+=1; continue
        if gv==mv: out['EQUAL_but_marked_wrong?']+=1
        elif abs(float(gv)-float(mv))<max(1e-6,abs(float(gv))*1e-4): out['approx_decimal_format']+=1
        else: out['truly_wrong_value']+=1
    return out
print('gen_1 wrong_answer subtypes:', subtype([json.loads(l) for l in open(W+'/gen_1.jsonl')]))
print('gen_3 wrong_answer subtypes:', subtype(g3))
print('gen_4 wrong_answer subtypes:', subtype(g4))
```