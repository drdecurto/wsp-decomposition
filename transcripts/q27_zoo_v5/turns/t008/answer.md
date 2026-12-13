

```python
# H: categorize wrong_answer: exact rational match vs float vs other; show examples by family/view
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json, re
from fractions import Fraction
rows=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
gold_by_id={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); gold_by_id[r['id']]=r
def parse_num(s):
    if s is None: return None
    if isinstance(s,(int,float)): return Fraction(s)
    s=str(s).strip()
    if not s: return None
    # try rational string
    try: return Fraction(s)
    except: pass
    # float?
    try:
        f=float(s)
        return Fraction(f).limit_denominator(10**12)
    except: return None
# categories
cats=Counter()
examples=defaultdict(list)
for row in rows:
    if row['correct']=='True': continue
    g=gold_by_id[row['id']]
    gold=json.loads(g['gold_response'])
    try:
        resp=json.loads(row['response'])
    except Exception:
        cats['invalid_json']+=1
        if len(examples['invalid_json'])<2: examples['invalid_json'].append(row['response'][:300])
        continue
    if set(resp.keys())!={'status','answer','facts','explanation'}:
        cats['wrong_keys']+=1
        if len(examples['wrong_keys'])<2: examples['wrong_keys'].append(str(set(resp.keys()))[:300])
        continue
    if resp.get('status')!=gold.get('status'):
        cats['wrong_status']+=1
        if len(examples['wrong_status'])<3: examples['wrong_status'].append((row['id'],row['language'],row['view'],row['family'],resp.get('status'),gold.get('status'),row['response'][:200]))
        continue
    if resp.get('facts')!=gold.get('facts'):
        cats['wrong_facts']+=1
        if len(examples['wrong_facts'])<3: examples['wrong_facts'].append((row['id'],row['view'],resp.get('facts'),gold.get('facts')))
        continue
    # status solved presumably; compare answer values
    if gold.get('status')!='solved':
        cats['other_non_solved']+=1
        if len(examples['other_non_solved'])<3: examples['other_non_solved'].append((row['id'],resp.get('answer'),gold.get('answer')))
        continue
    # solved: compare each key exact rational
    diff=[]
    for k,v in gold.get('answer',{}).items():
        a=parse_num(resp.get('answer',{}).get(k))
        b=parse_num(v)
        if a!=b:
            diff.append((k,resp.get('answer',{}).get(k),v))
    if not diff:
        cats['answer_equal_after_parse']+=1
        if len(examples['answer_equal_after_parse'])<3: examples['answer_equal_after_parse'].append((row['id'],row['response'][:300]))
    else:
        # is it numeric-close but float formatting?
        close_all=all((parse_num(d[1]) is not None and abs(float(parse_num(d[1]))-float(parse_num(d[2])))<1e-6*max(1,abs(float(parse_num(d[2]))))) for d in diff)
        cats['wrong_answer_numeric']+=1
        if len(examples['wrong_answer_numeric'])<5:
            examples['wrong_answer_numeric'].append((row['id'],row['language'],row['view'],row['family'],diff[:2],close_all))
print(cats)
for k,v in examples.items():
    print('\n==',k)
    for e in v[:4]: print(e)
```