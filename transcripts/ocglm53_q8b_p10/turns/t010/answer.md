```python
# Quantify wrong_answer: value-equal-but-format vs truly wrong (fixed for failure=None)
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
def fv(x):
    try: return Fraction(str(x).strip())
    except: return None
wa=[g for g in G if g['failure'] and 'wrong_answer' in g['failure'].split('+')]
print('N wrong_answer',len(wa),'| all failures:',dict(collections.Counter(g['failure'] for g in G)))
nval=nexact=nkeys=0; famfmt=collections.Counter(); famtrue=collections.Counter()
for g in wa:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['response'])
    if not m: continue
    ma=m.get('answer') or {}; ga=gold.get('answer') or {}
    if set(ma)!=set(ga): nkeys+=1; continue
    valok=all(fv(ma[k]) is not None and fv(ga[k]) is not None and fv(ma[k])==fv(ga[k]) or (fv(ma[k]) and fv(ga[k]) and abs(float(fv(ma[k]))-float(fv(ga[k])))<1e-9*max(1,abs(float(fv(ga[k]))))) for k in ga)
    if valok and all(str(ma[k])==str(ga[k]) for k in ga): nexact+=1
    elif valok: nval+=1; famfmt[pr['family']]+=1
    else: famtrue[pr['family']]+=1
print('same-keys rows: exact=%d value-equal-format-diff=%d diff-keys=%d'%(nexact,nval,nkeys))
print('FMT-ONLY by fam',dict(famfmt))
print('TRUE-WRONG by fam',dict(famtrue))
sl=collections.Counter()
for g in G:
    m=pm(g['response'])
    if m and isinstance(m.get('answer'),dict) and m['answer'] and g['expected_status']=='solved':
        sl['frac' if any('/' in str(v) for v in m['answer'].values()) else 'nofrac']+=1
print('MODEL ANSWER STYLE (solved rows)',dict(sl))
for g in wa[:10]:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['response'])
    print('WA %-9s %-6s M=%s G=%s'%(pr['family'],pr['view'][:6],json.dumps((m or {}).get('answer'),ensure_ascii=False)[:85],json.dumps(gold.get('answer'),ensure_ascii=False)[:85]))
```