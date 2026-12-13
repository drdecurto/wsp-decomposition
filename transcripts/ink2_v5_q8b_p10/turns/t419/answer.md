```python
# Decompose errors further: does the model produce decimal when gold is fraction (string mismatch only), or actually wrong?
# Also check the grader leniency hypothesis by comparing float equality
import json, sympy as sp
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
dec_string = 0; frac_string = 0; other = 0
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    g = json.loads(gold[r['id']]['gold_response'])
    try: resp = json.loads(r['response'])
    except Exception: continue
    for k, gv in g['answer'].items():
        mv = resp.get('answer', {}).get(k)
        if mv is None: continue
        ms, gs = str(mv), str(gv)
        if '/' in gs and '/' not in ms:
            try:
                if abs(float(ms) - float(sp.Rational(gs))) < 1e-9:
                    dec_string += 1
                    continue
            except Exception: pass
            other += 1
        elif '/' in gs:
            frac_string += 1
        else:
            other += 1
print('model gave decimal approx equal to gold fraction:', dec_string)
print('model gave fraction string (mismatch real):', frac_string)
print('other:', other)
```