Major finding: the model often computes the correct value but writes a rounded decimal instead of the exact rational string. Let me quantify this precisely (with looser tolerance and expression parsing).```python
# Quantify value-known-but-format-wrong across all 512 rows; check fraction-writing correlates; facts numeric acceptance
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
        if re.fullmatch(r'-?\d+(\.\d+)?([eE]-?\d+)?',s): return Fraction(s)
        if re.fullmatch(r'-?\d+/-?\d+',s): return Fraction(s)
        return None
    except: return None
cat=collections.Counter(); famcat=collections.defaultdict(collections.Counter)
for g in G:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['response'])
    if g['correct']: cat['CORRECT']+=1; famcat[pr['family']]['CORRECT']+=1; continue
    if not m: cat['unparseable']+=1; continue
    ga=gold.get('answer') or {}; ma=m.get('answer') or {}
    if gold['status']!='solved': 
        cat['nonsolved_'+g['failure'][:12]]+=1; continue
    if set(ma)!=set(ga) or not ma: cat['ans_keys']+=1; continue
    vals_ok=all(val(ma[k]) is not None and val(ga[k]) is not None and abs(float(val(ma[k]))-float(val(ga[k])))<=1e-6*max(1.0,abs(float(val(ga[k])))) for k in ga)
    exact=all(str(ma[k])==str(ga[k]) for k in ga)
    if exact: cat['other_'+str(g['failure'])[:14]]+=1
    elif vals_ok: cat['VALUE_OK_FMT']+=1; famcat[pr['family']]['VALUE_OK_FMT']+=1
    else:
        # near-miss?
        near=all(val(ma[k]) is not None and val(ga[k]) is not None and abs(float(val(ma[k]))-float(val(ga[k])))<=0.03*max(1.0,abs(float(val(ga[k])))) for k in ga)
        cat['NEAR_MISS(3%)' if near else 'VALUE_WRONG']+=1
        famcat[pr['family']]['NEAR' if near else 'WRONG']+=1
print('CATEGORIES:',dict(cat.most_common()))
for f in famcat: print(' ',f,dict(famcat[f]))
# do correct rows ever use numeric (non-string) facts? -> grader tolerance probe
numfacts=0; strfacts=0
for g in G:
    if not g['correct']: continue
    m=pm(g['response'])
    if m and isinstance(m.get('facts'),dict):
        for k,v in m['facts'].items():
            if isinstance(v,str): strfacts+=1
            else: numfacts+=1
print('CORRECT rows facts value types: str=%d nonstr=%d'%(strfacts,numfacts))
# correlates of fraction writing
fracrows=[g for g in G if (pm(g['response']) or {}).get('answer') and any('/' in str(v) for v in pm(g['response'])['answer'].values())]
print('FRAC-WRITING rows:',len(fracrows),'langs:',dict(collections.Counter(byid[g['id']]['language'] for g in fracrows)),'fams:',dict(collections.Counter(byid[g['id']]['family'] for g in fracrows)))
print('frac rows correct:',sum(1 for g in fracrows if g['correct']),'of',len(fracrows))
```