```python
# Decompose gen_3 gains by family x variant: value-right rate (rational equality), fraction mode,
# and where D's +38pts came from. This determines whether fraction-mode steering alone can capture it.
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
meta=json.loads(open(W+'/pv_meta.json').read())
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
def pf(x):
    try:
        if isinstance(x,bool): return None
        if isinstance(x,(int,float)): return Fraction(x)
        return Fraction(str(x).strip())
    except Exception: return None
tab=collections.Counter(); val=collections.Counter(); mode=collections.Counter()
for r,m in zip(G,meta):
    if m['status']!='solved': continue
    fam=m['family']; v=m['v']
    gold=json.loads(P[r['id']]['gold_response']); ga=gold.get('answer') or {}
    tab[(v,fam,'n')]+=1; tab[(v,fam,'ok')]+=int(bool(r['correct']))
    try: ma=json.loads(r['response'], parse_float=str).get('answer') or {}
    except Exception: ma={}
    s=' '.join(str(x) for x in ma.values())
    md='frac' if '/' in s else ('dec' if '.' in s else ('int' if s else 'empty'))
    mode[(v,fam,md)]+=1
    gv=[pf(x) for x in ga.values()]; mv=[pf(x) for x in ma.values()]
    if None in gv or None in mv or sorted(map(str,ga))!=sorted(map(str,ma)): vr='unparsed'
    elif all(a==b for a,b in zip(gv,mv)): vr='exact'
    elif all(abs(float(a-b))<=1e-9*max(1,abs(float(a))) for a,b in zip(gv,mv)): vr='apprx'
    else: vr='wrong'
    val[(v,fam,vr)]+=1
fams=['affine','energy','mean','product','rate','variance']
print('=== solved-expected rows (60 per family): variant x family ===')
print('fam       ', ' '.join('%-22s'%v for v in ['A','B','C','D']))
for f in fams:
    row=[]
    for v in ['A','B','C','D']:
        ok=tab[(v,f,'ok')]; n=tab[(v,f,'n')]
        vr={k:val[(v,f,k)] for k in ['exact','apprx','wrong','unparsed'] if val[(v,f,k)]}
        md={k[2]:mode[(v,f,k[2])] for k in mode if k[0]==v and k[1]==f}
        row.append('ok%2d %s %s'%(ok, {k:vr[k] for k in ['exact','apprx'] if k in vr}, md))
    print('%-9s '%f, ' '.join('%-22s'%x for x in row))
print()
print('=== value-right (exact+apprx) by variant ===')
for v in ['A','B','C','D']:
    vr={f:(val[(v,f,'exact')]+val[(v,f,'apprx')]) for f in fams}
    ok={f:tab[(v,f,'ok')] for f in fams}
    print(v, 'value-right', vr, 'sum', sum(vr.values()), '| ok', ok, 'sum', sum(ok.values()))
```