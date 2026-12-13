The picture: biggest fixable bucket is "knows the value, writes rounded decimal instead of exact rational". Let me verify explanations and tokenization details.```python
# Check: explanations containing gold fraction; tokenizer behavior for fraction vs decimal; energy/variance examples
import json, collections, re
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def val(x):
    try:
        s=str(x).strip()
        if re.fullmatch(r'-?\d+(\.\d+)?',s) or re.fullmatch(r'-?\d+/-?\d+',s): return Fraction(s)
    except: pass
    return None
nf=0; ne=0; ex=[]
for g in G:
    if g['correct']: continue
    m=pm(g['response'])
    if not m: continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if gold['status']!='solved': continue
    ma=m.get('answer') or {}; ga=gold.get('answer') or {}
    if set(ma)!=set(ga): continue
    if not all(val(ma[k]) is not None and abs(float(val(ma[k]))-float(val(ga[k])))<=0.03*max(1.0,abs(float(val(ga[k])))) for k in ga): continue
    nf+=1
    e=(m.get('explanation') or '')
    if any(str(v) in e for v in ga.values()): ne+=1
    if len(ex)<7: ex.append((pr['family'],pr['language'],str(ma)[:40],str(ga)[:30],e[:110]))
print('value-right(3%%) rows=%d, whose explanation contains gold value=%d'%(nf,ne))
for x in ex: print('EX %-9s %s M=%s G=%s E=%s'%x)
# tokenizer
for s in ['76523/9','8502.555555555556','6050/37','163.78378378378378','"x": "76523/9"','/','.']:
    print('TOK',repr(s),tok.encode(s).ids, [tok.decode([i]) for i in tok.encode(s).ids][:12])
```