Now I have the full picture. The previous session found: (1) pass-1 accuracy 81/512 ≈ 15.8%; (2) biggest fixable bucket: `wrong_answer` rows where the model writes a rounded **decimal** (`8502.555555555556`) instead of the exact rational (`76523/9`) — value right, format wrong; (3) pass-2 teacher-forcing localized the decision: after the integer part of an answer value the model prefers `.` (118/160) over `/` (13/160). Let me re-derive the full failure breakdown from gen_1.jsonl to quantify all targets precisely:```python
# Re-analyze gen_1.jsonl: accuracy by family/view, failure taxonomy, format-vs-value split
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
print('N',len(G),'correct',sum(g['correct'] for g in G))
print('FAIL',dict(collections.Counter(g['failure'] for g in G if not g['correct'])))
# accuracy by family (solved-expected only) and by view
byfam=collections.defaultdict(lambda:[0,0])
byview=collections.defaultdict(lambda:[0,0])
for g in G:
    if g['expected_status']!='solved': continue
    byfam[g['family']][0]+=g['correct']; byfam[g['family']][1]+=1
    byview[g['view']][0]+=g['correct']; byview[g['view']][1]+=1
print('SOLVED-EXP by fam:', {k:'%d/%d'%(v[0],v[1]) for k,v in sorted(byfam.items())})
print('SOLVED-EXP by view:', {k:'%d/%d'%(v[0],v[1]) for k,v in sorted(byview.items())})
# boundary rows
bnd=[g for g in G if g['view']=='boundary']
print('BOUNDARY n=%d correct=%d'%(len(bnd),sum(g['correct'] for g in bnd)))
print('BOUNDARY expected:',dict(collections.Counter(g['expected_status'] for g in bnd)))
bst=collections.Counter((g['expected_status'],(pm(g['response']) or {}).get('status')) for g in bnd)
print('BOUNDARY exp->model:',dict(bst))
# wrong_answer taxonomy
wa=[g for g in G if g['failure']=='wrong_answer']
tax=collections.Counter(); fmt_ok=[]
for g in wa:
    m=pm(g['response']); pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if not m or not isinstance(m.get('answer'),dict) or not m['answer']: tax['no_answer']+=1; continue
    ga=gold['answer']
    if set(m['answer'])!=set(ga): tax['keys']+=1; continue
    k=sorted(ga)[0]; mv=F(m['answer'][k]); gv=F(ga[k])
    if mv is None: tax['expr_or_unparsable']+=1; continue
    if mv==gv: tax['EXACT_RATIONAL']+=1   # would be correct if format matched
    elif abs(float(mv)-float(gv))<=0.03*max(1,abs(float(gv))): tax['near3%']+=1
    else: tax['far']+=1
    s=str(m['answer'][k])
    if '.' in s: tax['has_dot']+=1
    if '/' in s: tax['has_slash']+=1
print('WRONG_ANSWER n=%d'%len(wa), dict(tax))
# gold value format: how often gold answers are non-integer fractions in pass1 solved rows
gf=collections.Counter()
for g in G:
    if g['expected_status']!='solved': continue
    gold=json.loads(byid[g['id']]['gold_response']); k=sorted(gold['answer'])[0]
    v=F(gold['answer'][k]); gf['int' if v.denominator==1 else 'frac']+=1
print('GOLD value forms (solved rows):',dict(gf))
# of the wrong_answer rows with frac gold: does model's explanation contain the exact gold fraction string?
cnt=collections.Counter()
for g in wa:
    m=pm(g['response']); pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    ga=gold['answer']; k=sorted(ga)[0]; gv=F(ga[k]); mv=F((m or {}).get('answer',{}).get(k)) if m else None
    if gv is None or gv.denominator==1: continue
    gs=str(ga[k])  # e.g. '76523/9'
    e=(m or {}).get('explanation','') or ''
    cnt['goldfrac_in_expl' if gs in e else 'not_in_expl']+=1
    cnt['modelval_near' if (mv is not None and abs(float(mv)-float(gv))<=0.03*max(1,abs(float(gv)))) else 'modelval_far']+=1
print('FRAC-GOLD wrong_answer rows:',dict(cnt))
```