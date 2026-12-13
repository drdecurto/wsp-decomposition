```python
# Detailed pattern analysis: for affine/rate solved rows, what do explanation and answer look like?
# Determine: does answer copy decimal from explanation? Does answer start with numerator or intpart?
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def PF(s):
    s=str(s).strip().strip('"')
    try:
        if '/' in s: a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
pat=collections.Counter(); ex=collections.defaultdict(list)
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    if r['view']=='boundary' or gold['status']!='solved' or r['family'] not in ('affine','rate'): continue
    try: m=json.loads(r['response'])
    except Exception: pat['unparse']+=1; continue
    ans=m.get('answer'); expl=m.get('explanation','')
    if not isinstance(ans,dict) or set(ans)!=set(gold['answer']): pat['anskeys']+=1; continue
    k=list(gold['answer'])[0]; g=gold['answer'][k]; av=str(ans[k])
    gf=PF(g); gdec = float(gf) if gf else None
    num,den=(str(gf.numerator),str(gf.denominator)) if gf and gf.denominator!=1 else (None,None)
    # classify answer
    if re.fullmatch(r'-?\d+\.\d+',av): acls='decimal'
    elif re.fullmatch(r'-?\d+',av): acls='int'
    elif re.fullmatch(r'-?\d+/\d+',av): acls='frac'
    else: acls='other'
    # explanation features
    has_pq = (num in expl) and (den in expl) if num else False
    has_pq_slash = bool(num and re.search(re.escape(num)+r'\s*/\s*'+re.escape(den),expl))
    has_dec = re.search(re.escape(av[:8]),expl) is not None if acls=='decimal' else False
    # does answer start with numerator digits or intpart?
    starts_num = num and av.startswith(num[:2]) if num else None
    key=(r['family'],acls,'expl_pq' if has_pq_slash else ('expl_num' if has_pq else 'expl_no'), 'expl_has_dec' if has_dec else 'expl_no_dec')
    pat[key]+=1
    if len(ex[key])<3: ex[key].append((r['id'],av[:22],expl[:160]))
for k,v in pat.most_common(22): print(v,k)
print()
for k,v in list(ex.items())[:10]:
    print('==',k)
    for i,a,e in v: print('  ',i,'ans=',a,'| expl:',e)
```