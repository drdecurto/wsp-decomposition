```python
# Hypothesis: quantify how many rows have correct status+answer but fail solely due to facts format (product total, boundary null).
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
prac={}
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); prac[r['id']]=r
gen=[json.loads(l) for l in open(os.path.join(work,'gen_8_original.jsonl'))]

def parse(s):
    try: return json.loads(s)
    except: return None

recover_total_expr=[]; recover_null=[]; recover_other=[]
product_status_answer_ok=0
for r in gen:
    g=prac[r['id']]; gold=parse(g['gold_response']); pred=parse(r['response'])
    if pred is None or gold is None: continue
    if pred.get('status')!=gold.get('status') or pred.get('answer')!=gold.get('answer'): continue
    facts_g=gold.get('facts',{}); facts_p=pred.get('facts',{})
    if facts_p==facts_g: continue
    # identify mismatches
    mism=[]
    for k in set(facts_g)|set(facts_p):
        gv=facts_g.get(k,'<missing>'); pv=facts_p.get(k,'<missing>')
        if gv!=pv: mism.append((k,gv,pv))
    if all(isinstance(gv,str) and isinstance(pv,str) and gv.replace(' ','')==pv.replace(' ','') for k,gv,pv in mism):
        recover_other.append(r['id'])
    if all(gv is None and isinstance(pv,str) and pv.strip() in {'?','??','unknown','missing'} for k,gv,pv in mism):
        recover_null.append(r['id'])
    if r['family']=='product' and any(k=='total' and isinstance(gv,(int,str)) and isinstance(pv,str) and ('+' in pv or '=' in pv) for k,gv,pv in mism):
        recover_total_expr.append(r['id'])
    if r['family']=='product': product_status_answer_ok+=1

print('rows with status+answer correct but facts wrong:', product_status_answer_ok if False else '')
print('recover boundary null only:', len(recover_null))
print('recover total expr only:', len(recover_total_expr))
print('recover other whitespace:', len(recover_other))
# overall how many rows have status+answer exactly correct
sa=sum(1 for r in gen if (parse(r['response']) or {}).get('status')==parse(prac[r['id']]['gold_response']).get('status') and (parse(r['response']) or {}).get('answer')==parse(prac[r['id']]['gold_response']).get('answer'))
print('status+answer correct total:', sa, 'of which facts also correct:', sum(1 for r in gen if r['correct']))
# product status+answer correct?
prod=[r['id'] for r in gen if r['family']=='product' and (parse(r['response']) or {}).get('answer')==parse(prac[r['id']]['gold_response']).get('answer')]
print('product correct answer:', len(prod))
```