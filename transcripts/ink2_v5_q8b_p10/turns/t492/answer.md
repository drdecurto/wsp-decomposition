```python
# Precise failure decomposition: value vs type mismatch in facts and answers
import json, os, re, collections
from fractions import Fraction
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids:
            practice[r['id']] = r

def parse_resp(text):
    m = re.search(r'\{.*\}', text, re.S)
    if not m: return None
    try: return json.loads(m.group(0))
    except Exception: return None

def to_frac(s):
    if isinstance(s, (int, float)):
        try: return Fraction(s).limit_denominator(10**15)
        except Exception: return None
    s = str(s).strip()
    try:
        if '/' in s:
            a, b = s.split('/', 1); return Fraction(int(a.strip()), int(b.strip()))
        return Fraction(s)
    except Exception: return None

rows = [json.loads(l) for l in open('gen_1.jsonl')]
wf = [r for r in rows if r['failure'] == 'wrong_facts']
print('wrong_facts:', len(wf))
cat = collections.Counter()
for r in wf:
    gold = json.loads(practice[r['id']]['gold_response'])
    mdl = parse_resp(r['response'])
    if mdl is None: cat['unparseable'] += 1; continue
    gf, mf = gold.get('facts', {}), mdl.get('facts', {})
    if set(gf) != set(mf):
        if set(gf) - set(mf): cat['missing_key:'+','.join(sorted(set(gf)-set(mf)))] += 1
        else: cat['extra_key:'+','.join(sorted(set(mf)-set(gf)))] += 1
        continue
    mism = []
    for k in gf:
        gv, mv = gf[k], mf[k]
        if gv is None:
            if mv is None: continue
            cat[f'null_vs:{mv}' if not isinstance(mv,str) or mv=='?' else 'null_vs_?'] += 1; continue
        if mv is None:
            cat['val_vs_null'] += 1; mism.append(k); continue
        gfv, mfv = to_frac(gv), to_frac(mv)
        if gfv is not None and mfv is not None:
            if gfv == mfv:
                if type(gv) != type(mv): cat['num_vs_str_same_value'] += 1
                else: cat['same_value_same_type?'] += 1
            else: cat['different_value'] += 1
        else:
            if str(gv).strip() == str(mv).strip(): cat['same_str'] += 1
            else: cat['different_str'] += 1
for k,v in cat.most_common(30): print(k, v)
```