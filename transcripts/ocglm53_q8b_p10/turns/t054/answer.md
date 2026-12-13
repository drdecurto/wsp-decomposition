```python
# Classify solved-expected wrong-answer rows into: correct / val_right_fmt (value right, decimal
# format) / setup_right (gold p/q appears in the response text but answer value wrong) / setup_wrong.
# Also: boundary/status crosstab, facts-null handling, gold answer formats, fwd_2 meta. Then notes.md.
import json, collections, os, re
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

cat=collections.Counter(); catfam=collections.Counter(); ex=collections.defaultdict(list)
for r in G:
    p=P[r['id']]; gold=json.loads(p['gold_response']); fail=r['failure'] or ''
    if r['expected_status']!='solved': continue
    ga=gold.get('answer') or {}
    if r['correct']: c='correct'
    else:
        try: ma=json.loads(r['response']).get('answer') or {}
        except Exception: ma=None
        if not isinstance(ma,dict) or sorted(map(str,ma))!=sorted(map(str,ga)): c='ans_keys/unparsed'
        else:
            gv=[pf(v) for v in ga.values()]; mv=[pf(v) for v in ma.values()]
            if None in gv or None in mv: c='ans_keys/unparsed'
            elif all(a is not None and b is not None and abs(float(a-b))<=1e-9*max(1,abs(float(a))) for a,b in zip(gv,mv)): c='val_right_fmt'
            else:
                txt=r['response']
                g=gv[0]; pat=re.compile(r'\b%d\s*/\s*%d\b' % (g.numerator,g.denominator))
                c='setup_right' if pat.search(txt) else 'setup_wrong'
    cat[c]+=1; catfam[(c,r['family'])]+=1
    if len(ex[c])<3 and c!='correct': ex[c].append((r['family'],r['view'],r['language'],str(r['response'])[:220]))
print('=== solved-expected rows (n=%d) ===' % sum(cat.values())); [print(k,v) for k,v in cat.most_common()]
print('--- by family ---')
fams=sorted(set(f for _,f in catfam))
print('fam      ', ' '.join('%13s'%k for k,_ in cat.most_common()))
for f in fams: print('%-8s '%f, ' '.join('%13d'%catfam[(k,f)] for k,_ in cat.most_common()))
for c in ex:
    print('--- examples', c)
    for e in ex[c]: print('   ', e[0],e[1],e[2],'|',e[3].replace('\n',' '))
# non-solved rows: status crosstab + facts null handling
st=collections.Counter(); nul=collections.Counter()
for r in G:
    if r['expected_status'] in (None,'solved'): continue
    try: ms=json.loads(r['response']).get('status')
    except Exception: ms='<unparsed>'
    st[(r['expected_status'],ms)]+=1
    gold=json.loads(P[r['id']]['gold_response']); gf=gold.get('facts') or {}
    if any(v is None for v in gf.values()): nul['gold_has_null']+=1
print('=== expected -> model status ==='); [print(k,v) for k,v in st.most_common()]
# gold answer formats across ALL solved practice rows
gf=collections.Counter()
for d in P.values():
    g=json.loads(d['gold_response'])
    if g['status']!='solved': continue
    for v in (g.get('answer') or {}).values():
        s=str(v); gf['slash' if '/' in s else ('int' if s.lstrip('-').isdigit() else 'other')]+=1
print('=== gold answer value formats (all practice solved rows) ===', dict(gf))
print('=== fwd_2 meta ===', json.load(open(W+'/fwd_2/meta.json')) if os.path.exists(W+'/fwd_2/meta.json') else 'missing')
```

**Output.** solved-expected n=408: correct 62, val_right_fmt 44, setup_right 27, setup_wrong 255, ans_keys/unparsed 20. By family (correct/val_right/setup_right/setup_wrong/unparsed): affine 24/20/3/1/1; energy 2/3/2/54/0; mean 5/7/1/42/0; product 9/3/2/26/1; rate 9/8/17/23/3; variance 13/3/2/24/2. Examples: val_right_fmt affine base en `{"status":"solved","answer":{"x":"8502.555555555556"},...` ; setup_right rate base en answer "5/3"-gold, response contains "5/3" in explanation but answer "1.6666666666666667"; setup_wrong energy zh-cn `{"answer":{"hours":"640"}...`. Expected→model status: needs_clarification→solved 30, →needs_clarification 6, →unbounded 2, →infeasible 1; unbounded→solved 25, →unbounded 0(!), →needs_clarification 1; infeasible→solved 12, →infeasible 13. Gold answer formats: slash 14754, int 4317, other 0. fwd_2 meta missing.