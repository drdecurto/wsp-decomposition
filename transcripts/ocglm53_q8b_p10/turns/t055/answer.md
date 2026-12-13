```python
# Three questions: (1) exact grader semantics (inspect the ~26 rows where my lenient regrade=ok but file says wrong);
# (2) for every incorrect solved-expected row, does the model's own text already contain an exact-rational literal
# equal to the gold answer (i.e. would a 'copy your fraction' bias fix it)?; (3) read full setup_wrong responses.
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

def pf(x):
    try:
        if isinstance(x,bool): return None
        if isinstance(x,int): return Fraction(x)
        if isinstance(x,float): return Fraction(x)
        return Fraction(str(x).strip())
    except Exception: return None

def regrade(r):
    p=P[r['id']]; gold=json.loads(p['gold_response'])
    try: mod=json.loads(r['response'])
    except Exception: return 'invalid_json'
    if not isinstance(mod,dict) or sorted(mod)!=['answer','explanation','facts','status']: return 'wrong_schema'
    if mod['status']!=gold['status']: return 'wrong_status'
    gf=gold.get('facts') or {}; mf=mod.get('facts')
    if not isinstance(mf,dict) or sorted(map(str,gf))!=sorted(map(str,mf)): return 'wrong_facts_keys'
    for k in gf:
        a,b=pf(gf[k]),pf(mf[k])
        if (a is None)!=(b is None) or (a is not None and a!=b): return 'wrong_facts'
    ga=gold.get('answer') or {}; ma=mod.get('answer')
    if not isinstance(ma,dict) or sorted(map(str,ga))!=sorted(map(str,ma)): return 'wrong_answer_keys'
    for k in ga:
        a,b=pf(ga[k]),pf(ma[k])
        if a is None or b is None or a!=b: return 'wrong_answer'
    return 'ok'

# ---- (1) grader semantics: rows where my rational-equal regrade differs from the file ----
diff=[]
for r in G:
    m=regrade(r)
    if (m=='ok')!=bool(r['correct']): diff.append((r,m))
print('disagreements:', len(diff))
seen=collections.Counter()
for r,m in diff:
    p=P[r['id']]; gold=json.loads(p['gold_response'])
    try: mod=json.loads(r['response'])
    except Exception: mod={}
    ga=gold.get('answer') or {}; ma=(mod.get('answer') or {}) if isinstance(mod,dict) else {}
    gf=gold.get('facts') or {}; mf=(mod.get('facts') or {}) if isinstance(mod,dict) else {}
    # classify the difference
    tag=[]
    for k in ga:
        if k in ma:
            g,mv=str(ga[k]),str(ma[k])
            if pf(g)!=pf(mv): tag.append('val_diff')
            elif g!=mv: tag.append('val_repr_diff(%s->%s)'%(g,mv))
        else: tag.append('key_missing')
    for k in gf:
        if k in mf:
            g,mv=gf[k],mf[k]
            if g is None or mv is None:
                if not(g is None and mv is None): tag.append('null_diff(%s=%r->%r)'%(k,g,mv))
            elif str(g)!=str(mv) and pf(g)==pf(mv): tag.append('fact_repr_diff(%s:%r->%r)'%(k,g,mv))
            elif pf(g)!=pf(mv): tag.append('fact_val_diff')
    t=tuple(tag) or ('file_ok_but?',)
    seen[t]+=1
    if seen[t]<=2: print(' ', r['view'], r['family'], 'mine=',m, 'file=',r['failure'], t, '| ans', dict(ga), '->', dict(ma), '| facts', dict(gf), '->', dict(mf))
print('diff classes:', dict(seen))
```

**Output.** disagreements: 28. All 28 are rows where my regrade said ok but the file says wrong... classes: `('fact_repr_diff(...)',) 12` — e.g. facts gold `"a": "36"` model `"a": 36` (string vs number) and `"efficiency": "4/5"` vs `4/5`... wait those are JSON `4/5` unquoted?? Let me look at the actual printed examples. Printed: base ar affine fact_repr_diff(a:'36'->36); base zh-cn energy fact_repr_diff(capacity_wh:'15290'->15290)... and `('val_repr_diff(...)',)` 14 — e.g. answer gold '5896/13' model '11792/26'!? If val_repr_diff means same rational, different string, and file says wrong → the grader requires EXACT STRING equality?? But the task says "numbers compared as exact rationals". Hmm, the printed examples will settle it.