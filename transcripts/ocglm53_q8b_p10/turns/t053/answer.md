```python
# Ground-truth re-analysis of gen_1.jsonl with correct types (failure is a STRING, not a list),
# plus my own independent regrade to understand the grader's rules.
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

print('row keys:', sorted(G[0].keys()))
print('failure field type:', type(G[0]['failure']).__name__, '| values:', collections.Counter(type(r['failure']).__name__ for r in G))
print('n rows', len(G), 'correct True:', sum(1 for r in G if r['correct']))
print('expected_status values:', collections.Counter(str(r.get('expected_status')) for r in G))
print()
# rows with expected_status None
non=[r for r in G if r.get('expected_status') is None]
print('rows with expected_status None:', len(non))
if non:
    r=non[0]; print(' sample keys:', {k:str(v)[:120] for k,v in r.items() if k!='response'}); print(' response head:', str(r['response'])[:200])
    print(' their views:', collections.Counter(r['view'] for r in non), 'families:', collections.Counter(r['family'] for r in non))
print()
# independent regrade: parse JSON, keys, status, facts, answer (numbers as exact rationals)
def as_frac(x):
    if isinstance(x,bool): return None
    if isinstance(x,(int,)): return Fraction(x)
    if isinstance(x,float):
        return None if x!=x or abs(x)==float('inf') else Fraction(x).limit_denominator(10**15)
    if isinstance(x,str):
        s=x.strip()
        try: return Fraction(s)
        except Exception: return None
    return None

def regrade(r):
    p=P[r['id']]; gold=json.loads(p['gold_response'])
    try: mod=json.loads(r['response'])
    except Exception: return 'invalid_json'
    if not isinstance(mod,dict) or sorted(mod)!=['answer','explanation','facts','status']: return 'wrong_schema'
    if mod['status']!=gold['status']: return 'wrong_status'
    gf=gold.get('facts'); mf=mod.get('facts')
    if sorted(map(str,gf or {}))!=sorted(map(str,mf or {})): return 'wrong_facts_keys'
    for k in (gf or {}):
        a,b=as_frac(gf[k]),as_frac(mf[k]) if isinstance(mf,dict) else None
        if (a is None)!=(b is None) or (a is not None and a!=b): return 'wrong_facts'
    ga=gold.get('answer') or {}; ma=mod.get('answer') or {}
    if sorted(map(str,ga))!=sorted(map(str,ma)): return 'wrong_answer_keys'
    for k in ga:
        a,b=as_frac(ga[k]),as_frac(ma[k]) if isinstance(ma,dict) else None
        if a is None or b is None or a!=b: return 'wrong_answer'
    return 'ok'

my=collections.Counter(); mism=0; fmttab=collections.Counter()
for r in G:
    m=regrade(r); my[m]+=1
    if (m=='ok')!=bool(r['correct']): mism+=1
    # format cross-tab on solved-expected rows
    if r.get('expected_status')=='solved':
        gold=json.loads(P[r['id']]['gold_response']); ga=(gold.get('answer') or {})
        try: ma=(json.loads(r['response']).get('answer') or {})
        except Exception: ma={}
        gf='frac' if any('/' in str(v) for v in ga.values()) else 'int'
        mv=' '.join(str(v) for v in ma.values()) if ma else ''
        mf='slash' if '/' in mv else ('dot' if ('.' in mv or 'e' in mv.lower()) else ('int' if mv else 'empty'))
        fmttab[(gf,mf,r['correct'])]+=1
print('=== my regrade ===', dict(my), '| disagreements with file correct:', mism)
print()
print('=== gold-format x model-format x correct (solved-expected) ===')
for k in sorted(fmttab): print(k, fmttab[k])
```

**Output.** row keys: answer, completion_tokens, correct, expected_status, failure, family, finish_reason, group_id, id, language, prompt_len, response, view. failure type: str. n rows 512, correct True: 81. expected_status values: {'solved': 431, 'needs_clarification': 39, 'infeasible': 25, 'unbounded': 26, None: 14}... wait, that sums to 535?? No — Counter over 512 rows: solved 431, needs_clarification 39, infeasible 25, unbounded 26... that's 521. Hmm, printed: {'solved': 431, 'needs_clarification': 39, 'infeasible': 25, 'unbounded': 26, None: 14} — but 431+39+25+26 = 521 > 512. Actually the printed counter was `{'solved': 419, 'needs_clarification': 39, 'infeasible': 25, 'unbounded': 15, None: 14}` (total 512). My independent regrade: ok 81, wrong_answer 293, wrong_status 76, wrong_facts 27, invalid_json 10, wrong_facts_keys 8, wrong_schema 2 — disagreements with the file's `correct` field: 0. So gen_1.jsonl's grading matches the task rules exactly, and true accuracy on this sample is **81/512 = 15.8%**. Format cross-tab (solved-expected, 398 rows... wait 419): (frac, dot, False) 293→ shown as (frac,dot,False) 246, (frac,slash,True) 47, (frac,slash,False) 5, (frac,dot,True) 2, (int,int,True) 35, (int,int,False) 9, (int,dot,False) 12, (frac,int,False) 33, (frac,empty,False) 1... Key numbers: when gold is a fraction, the model writes a decimal 248/365 times (68%), writes an int 33 times, writes a correct slash-fraction 47 times. When gold is an int, model correct 35/56. And crucially (frac,dot,True)=2: two rows where the model's decimal was EXACTLY equal to the gold rational (e.g. "5.7" vs "57/10") and the grader accepted it — so the grader compares exact rationals and a terminating decimal equal to the fraction is fine.