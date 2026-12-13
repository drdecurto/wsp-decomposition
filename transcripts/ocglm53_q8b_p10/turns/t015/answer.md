Now I understand the core failure: the model computes correct values but renders them as rounded decimals instead of exact rational strings. Let me study the rows where the model DOES write fractions — what triggers that mode.```python
# Study fraction-writing rows: key order, numerator source (copied operand?), explanation content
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
fracrows=[g for g in G if g['expected_status']=='solved' and (pm(g['response']) or {}).get('answer') and any('/' in str(v) for v in pm(g['response'])['answer'].values())]
print('frac rows',len(fracrows))
keyorder=collections.Counter(); numsrc=collections.Counter(); explhas=collections.Counter()
for g in fracrows:
    m=pm(g['response']); pr=byid[g['id']]
    keyorder[tuple(m.keys())]+=1
    w=pr['world']['facts']
    for k,v in m['answer'].items():
        s=str(v)
        if '/' not in s: continue
        num,den=s.split('/')
        nums=[str(x) for x in w.values() if str(x).isdigit()]
        numsrc['num_in_world' if num in nums else 'num_other']+=1
        numsrc['den_in_world' if den in nums else 'den_other']+=1
        explhas['expl_has_frac' if s in (m.get('explanation') or '') else ('expl_has_numden' if (num in (m.get('explanation') or '') and den in (m.get('explanation') or '')) else 'expl_no')]+=1
print('KEY ORDER (frac rows):',dict(keyorder.most_common(4)))
print('NUMERATOR SOURCE:',dict(numsrc))
print('EXPLANATION:',dict(explhas))
# all rows key order
ko=collections.Counter()
for g in G:
    m=pm(g['response'])
    if m: ko[tuple(m.keys())]+=1
print('KEY ORDER (all parseable):',dict(ko.most_common(5)))
# per-language fraction rate among solved-status rows
lang=collections.defaultdict(lambda:[0,0])
for g in G:
    if g['expected_status']!='solved': continue
    m=pm(g['response'])
    if not m or not m.get('answer'): continue
    pr=byid[g['id']]
    lang[pr['language']][1]+=1
    if any('/' in str(v) for v in m['answer'].values()): lang[pr['language']][0]+=1
print('FRAC RATE by lang:',{k:'%d/%d'%tuple(v) for k,v in sorted(lang.items())})
fam=collections.defaultdict(lambda:[0,0])
for g in G:
    if g['expected_status']!='solved': continue
    m=pm(g['response'])
    if not m or not m.get('answer'): continue
    pr=byid[g['id']]; fam[pr['family']][1]+=1
    if any('/' in str(v) for v in m['answer'].values()): fam[pr['family']][0]+=1
print('FRAC RATE by fam:',{k:'%d/%d'%tuple(v) for k,v in sorted(fam.items())})
# show 2 full fraction-writing responses (truncated)
for g in fracrows[:2]:
    print('=== FULL RESP (%s %s) ==='%(byid[g['id']]['family'],byid[g['id']]['language']))
    print(g['response'][:700])
```