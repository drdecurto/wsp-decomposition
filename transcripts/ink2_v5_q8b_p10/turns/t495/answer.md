```python
# Clean row-level classification of wrong_facts failures
import json, os, re, collections
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
def parse_resp(text):
    m = re.search(r'\{.*\}', text, re.S)
    if not m: return None
    try: return json.loads(m.group(0))
    except Exception: return None
rows = [json.loads(l) for l in open('gen_1.jsonl')]
# count rows with at least one issue in each category
import itertools
rowcat = collections.Counter()
for r in rows:
    if r['failure'] != 'wrong_facts': continue
    gold = json.loads(practice[r['id']]['gold_response'])
    mdl = parse_resp(r['response'])
    if mdl is None: rowcat['unparseable'] += 1; continue
    gf, mf = gold.get('facts', {}), mdl.get('facts', {})
    issues = set()
    if set(gf) != set(mf):
        issues.add('key_mismatch')
    else:
        for k in gf:
            gv, mv = gf[k], mf[k]
            if gv is None:
                if mv is not None: issues.add('null_vs_?' if mv == '?' else 'null_vs_other')
            elif mv is None:
                issues.add('val_vs_null')
            else:
                try:
                    fa = Fraction(gv) if not isinstance(gv,(int,float)) else Fraction(gv).limit_denominator(10**15)
                    fb = Fraction(mv) if not isinstance(mv,(int,float)) else Fraction(mv).limit_denominator(10**15)
                    if fa != fb: issues.add('different_value')
                    elif type(gv) != type(mv): issues.add('type_diff_same_value')
                except Exception:
                    if str(gv).strip() != str(mv).strip(): issues.add('different_str')
                    elif type(gv) != type(mv): issues.add('type_diff_same_value')
    rowcat['+'.join(sorted(issues)) if issues else 'NO_ISSUE_?'] += 1
for k,v in rowcat.most_common(): print(k, v)
```