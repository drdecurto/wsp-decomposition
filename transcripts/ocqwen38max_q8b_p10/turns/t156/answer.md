```python
# Hypothesis: compare model facts/answers vs gold to find systematic recoverable errors across families/views.
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
prac={}
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); prac[r['id']]=r

def load_jsonl(p):
    return [json.loads(l) for l in open(p)]
gen=load_jsonl(os.path.join(work,'gen_8_original.jsonl'))
print(len(gen))

def parse(s):
    try: return json.loads(s)
    except: return None

def val_type(v):
    if v is None: return 'null'
    if isinstance(v,(int,float,bool)): return type(v).__name__
    s=str(v)
    if '/' in s and s.replace('/','').replace('-','').replace(' ','').isdigit(): return 'frac'
    try:
        float(s); return 'dec' if '.' in s else 'int'
    except: return 'str'

cats=collections.Counter(); fact_mismatch_types=collections.Counter()
examples=[]
for r in gen:
    g=prac[r['id']]
    gold=parse(g['gold_response']); pred=parse(r['response'])
    if pred is None or gold is None: continue
    if r['failure'] is None: continue
    facts_g=gold.get('facts',{}); facts_p=pred.get('facts',{})
    ans_g=gold.get('answer',{}); ans_p=pred.get('answer',{})
    status_same = pred.get('status')==gold.get('status')
    facts_same = facts_p==facts_g
    ans_same = ans_p==ans_g
    key=f"{r['family']}/{r['view']}"
    if not facts_same:
        for k in set(facts_g)|set(facts_p):
            gv=facts_g.get(k,'<missing>'); pv=facts_p.get(k,'<missing>')
            if gv!=pv:
                fact_mismatch_types[(val_type(gv), val_type(pv))]+=1
                if len(examples)<10: examples.append((r['family'],r['view'],k,str(gv)[:40],str(pv)[:60]))
print('fact mismatch value-type gold->pred:', dict(fact_mismatch_types))
for e in examples: print(e)
```