```python
# Before spending the last exploratory pass, quantify whether stronger adapter doses actually move answers toward exact rational strings.
import re
fmt_re=re.compile(r'^-?\d+(?:/\d+)?$')
def answer_fmt(r):
    try:
        p=json.loads(r['response']); a=p.get('answer',{})
        if not a:return 'empty'
        vals=list(a.values())
        if all(isinstance(x,str) and fmt_re.fullmatch(x) for x in vals):
            return 'slash' if any('/' in x for x in vals) else 'integer_strings'
        if all(isinstance(x,str) for x in vals): return 'other_strings'
        return 'numeric_types'
    except:return 'invalid'
def facts_str(r):
    try:
        f=json.loads(r['response']).get('facts',{}); return all(v is None or isinstance(v,str) for v in f.values())
    except:return False
files=['gen_1.jsonl']+[f'gen_3_s{x}.jsonl' for x in ['0.25','0.5','1','1.5']]+[f'gen_6_s{x}.jsonl' for x in ['0.5','1','2','3','4']]+[f'gen_7_s{x}.jsonl' for x in ['0.5','1','2','3','4']]+[f'gen_8_s{x}.jsonl' for x in ['-2','1','2','3','4']]
for fn in files:
    z=list(map(json.loads,open(fn))); c=Counter(answer_fmt(r) for r in z)
    print(fn,'acc',round(np.mean([r['correct'] for r in z]),3),'fmt',dict(c),'facts_str',round(np.mean([facts_str(r) for r in z]),2))
# Inspect strongest v2 candidate's wrong-to-near-right changes at 1.5
orig={r['id']:r for r in map(json.loads,open('gen_3_original.jsonl'))}
ed=list(map(json.loads,open('gen_3_s1.5.jsonl')))
print('\nv2 strength 1.5 transitions to rational among wrong rows:')
n=0
for r in ed:
    o=orig[r['id']]
    if answer_fmt(o)!=answer_fmt(r) and answer_fmt(r) in ['slash','integer_strings']:
        print(r['family'],answer_fmt(o),'->',answer_fmt(r),r['correct'],r['response'][:170]); n+=1
        if n>=5:break
```