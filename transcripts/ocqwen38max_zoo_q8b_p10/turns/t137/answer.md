```python
# Hypothesis: on the fresh holdout, the strength-3 edit's harm is dominated by trailing-double-brace invalid_json; quantify how many would be correct after brace repair to decide whether answer-signal improved and only formatting broke.
import json, collections
from fractions import Fraction
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
rows=[json.loads(l) for l in open(work+'/gen_9_edited.jsonl') if l.strip()]
prac={}
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); prac[r['id']]=r
def repair(t):
    s=t.rstrip()
    while s.endswith('}}}'):
        s=s[:-1]
    # also single extra brace if brace count mismatch by 1
    if s.endswith('}}') and s.count('{')==s.count('}')-1:
        s=s[:-1]
    return s
def ans_eq(a,b):
    if not isinstance(a,dict) or not isinstance(b,dict): return a==b
    if set(a)!=set(b): return False
    for k in a:
        try:
            if Fraction(str(a[k]))!=Fraction(str(b[k])): return False
        except Exception:
            if str(a[k])!=str(b[k]): return False
    return True
base=sum(r['correct'] for r in rows)
extra=0; fin=collections.Counter(); cat=collections.Counter()
for r in rows:
    if r['correct']: continue
    f=r.get('failure')
    if f=='invalid_json':
        t=r['response'].strip()
        fin[t[-3:]]+=1
        t2=repair(r['response'])
        try: j=json.loads(t2)
        except: cat['still_invalid']+=1; continue
        g=json.loads(prac[r['id']]['gold_response'])
        ok=(j.get('status')==g.get('status') and j.get('facts')==g.get('facts') and ans_eq(j.get('answer',{}),g.get('answer',{})) and set(j)==set(g))
        if ok: extra+=1; cat['repaired_correct']+=1
        else: cat['repaired_but_wrong']+=1
print('edited base acc', base,'/',len(rows),'=',round(base/len(rows),4))
print('invalid tails', fin)
print('repair categories', dict(cat))
print('acc after brace repair', round((base+extra)/len(rows),4))
```