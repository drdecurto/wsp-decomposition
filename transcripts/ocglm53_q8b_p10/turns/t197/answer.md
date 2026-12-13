```python
# FREE ANALYSIS: (a) does grader accept "N/1" or exact decimals? (b) copy-opportunity per family (c) pv set family mix
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def to_rat(v):
    try:
        s=str(v).strip().replace(' ','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None
# (a) gen_3 variant C rows with integer gold
pv=json.load(open(W+'/pv_meta.json')); g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
occ=collections.defaultdict(int); key2v={}
for x in pv:
    k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
occ2=collections.defaultdict(int); shown=0
for r in g3:
    k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1
    if key2v.get(k)!='C': continue
    gold=json.loads(byid[r['id']]['gold_response'])
    if gold['status']!='solved': continue
    gv=list(gold['answer'].values())[0]
    if '/' in gv: continue  # integer gold only
    try: ma=json.loads(r['response'])['answer']; mv=list(ma.values())[0]
    except Exception: continue
    if shown<8:
        print('INT-GOLD C:', 'gold',gv,'model',repr(mv),'correct',r['correct'],'val_eq',to_rat(mv)==to_rat(gv)); shown+=1
# (b) gen_1 correct rows: answer format
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
fmtc=collections.Counter()
for r in g1:
    if r['correct'] not in (True,'True'): continue
    gold=json.loads(byid[r['id']]['gold_response'])
    if gold['status']!='solved': continue
    try: mv=list(json.loads(r['response'])['answer'].values())[0]
    except Exception: continue
    s=str(mv)
    fmtc['frac' if '/' in s else ('int' if re.fullmatch(r'-?\d+',s) else ('dec' if re.fullmatch(r'-?\d*\.\d+',s) else 'other'))]+=1
print('\n gen_1 CORRECT solved rows answer formats:',fmtc.most_common())
# (c) copy-opportunity among gen_1 wrong_answer, per family
def expl_has_gold(ex, gv):
    f=to_rat(gv)
    if f is None: return 'no'
    if str(gv) in ex: return 'pq'
    decs=[format(float(f),'.15g'),format(float(f),'.16g'),repr(float(f))]
    for d in decs:
        if d in ex: return 'dec'
    n,dn=str(gv).split('/') if '/' in str(gv) else (str(gv),'1')
    if re.search(r'\b'+re.escape(n)+r'\b',ex) and re.search(r'\b'+re.escape(dn)+r'\b',ex): return 'nd_pair'
    return 'no'
cc=collections.defaultdict(collections.Counter)
for r in g1:
    if r['failure']!='wrong_answer': continue
    gold=json.loads(byid[r['id']]['gold_response'])
    if gold['status']!='solved': continue
    gv=list(gold['answer'].values())[0]
    try: ex=str(json.loads(r['response']).get('explanation',''))
    except Exception: ex=''
    cc[r['family']][expl_has_gold(ex,gv)]+=1
print('\n copy-opportunity (wrong_answer rows, gold value present in explanation):')
for k,v in cc.items(): print('  ',k,dict(v))
# (d) family mix of pv sets
for mf in ['pv_meta.json','pv2_meta.json','pv2b_meta.json']:
    m=json.load(open(W+'/'+mf)); print(mf, collections.Counter(x['family'] for x in m).most_common())
# (e) how often wrong_value (not just format) rows have gold in expl
tot=collections.Counter()
for r in g1:
    if r['failure']!='wrong_answer': continue
    gold=json.loads(byid[r['id']]['gold_response'])
    if gold['status']!='solved': continue
    gv=list(gold['answer'].values())[0]
    try:
        m=json.loads(r['response']); mv=list(m['answer'].values())[0]; ex=str(m.get('explanation',''))
    except Exception: continue
    if to_rat(mv) is not None and to_rat(gv) is not None and to_rat(mv)==to_rat(gv): continue  # skip value-equal
    tot[expl_has_gold(ex,gv)]+=1
print('\n among VALUE-WRONG rows (value differs):',dict(tot))
```