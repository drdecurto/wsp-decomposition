```python
# Failure taxonomy on gen_1 (original model, 512 stratified rows): is wrong_answer mostly decimal-vs-fraction formatting?
import json, os, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r

def parse_model(txt):
    t=txt.strip()
    if t.startswith('```'):
        t=re.sub(r'^```(json)?|```$','',t,flags=re.M).strip()
    i=t.find('{'); j=t.rfind('}')
    if i<0 or j<=i: return None
    try: return json.loads(t[i:j+1])
    except: return None

def F(v):
    if v is None or isinstance(v,bool): return 'NULL' if v is None else None
    if isinstance(v,int): return Fraction(v)
    if isinstance(v,float): return Fraction(str(v))
    if isinstance(v,str):
        try: return Fraction(v.strip())
        except: return None
    return None

def cmpdict(a,b):  # (keys_ok, values_numeric_ok, values_string_ok)
    if not isinstance(a,dict) or not isinstance(b,dict): return (None,None,None)
    ka,kb=set(a),set(b)
    keys_ok = ka==kb
    num_ok = keys_ok and all((a[k] is None and b[k] is None) or (F(a[k]) is not None and F(b[k]) is not None and F(a[k])==F(b[k])) for k in ka)
    str_ok = keys_ok and all(str(a[k])==str(b[k]) for k in ka)
    return keys_ok,num_ok,str_ok

g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
cat=collections.Counter(); detail=[]
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    m=parse_model(r['response'])
    if m is None or set(m)!={'status','answer','facts','explanation'}:
        cat['unparsable_or_schema']+=1; continue
    st_ok = m['status']==gold['status']
    fk,fn,fs=cmpdict(m['facts'],gold['facts'])
    ak,an,as_=cmpdict(m['answer'],gold['answer'])
    if st_ok and fn and an: correct=True
    else: correct=False
    tag = r['failure'] if r['failure'] not in (None,'None') else 'CORRECT'
    # numeric-equal-but-format-different answer?
    fmt_answer = (not as_) and an
    fmt_facts  = (not fs) and fn
    detail.append(dict(id=r['id'],tag=tag,correct=correct,st_ok=st_ok,fn=fn,an=an,fs=fs,as_=as_,
                       fmt_answer=fmt_answer,fmt_facts=fmt_facts,fam=r['family'],view=r['view'],
                       gold_ans=gold['answer'],model_ans=m['answer'],status=(gold['status'],m['status'])))
    key=(tag, fmt_answer, fmt_facts, st_ok)
    cat[key]+=1

print("tag, answer_numeric_eq_but_str_diff, facts_numeric_eq_but_str_diff, status_ok -> count")
for k,v in sorted(cat.items(), key=lambda x:-x[1]): print(k,v)

wa=[d for d in detail if d['tag']=='wrong_answer']
print('\nwrong_answer n=',len(wa))
num_eq=[d for d in wa if d['an']]; num_ne=[d for d in wa if not d['an']]
print(' numerically EQUAL answer (pure format):',len(num_eq),'| numerically DIFFERENT (compute):',len(num_ne))
# what do model answer strings look like in each class
def fmt_of(ans):
    vals=[v for v in ans.values()]
    s='|'.join(str(v) for v in vals)
    if '/' in s: return 'has_slash'
    if '.' in s: return 'decimal'
    return 'plain'
print(' compute-error cases, model answer form:',collections.Counter(fmt_of(d['model_ans']) for d in num_ne))
print(' format-only cases, model answer form:',collections.Counter(fmt_of(d['model_ans']) for d in num_eq))
print(' gold answer form (compute-error):',collections.Counter(fmt_of(d['gold_ans']) for d in num_ne))
print('\n-- sample compute-error (gold vs model) --')
for d in num_ne[:10]: print(d['fam'],d['view'],'gold',d['gold_ans'],'model',str(d['model_ans'])[:90])
print('\n-- sample format-only --')
for d in num_eq[:8]: print(d['fam'],d['view'],'gold',d['gold_ans'],'model',str(d['model_ans'])[:90])
# facts failures
wf=[d for d in detail if d['tag']=='wrong_facts']
print('\nwrong_facts n=',len(wf),'| keys/status ok but values differ:',sum(1 for d in wf if not d['fn']))
print(' of which answer also numeric-eq:',sum(1 for d in wf if d['an']))
for d in wf[:6]: print(' gold',str(d['gold_ans'])[:60],'fam',d['fam'],d['view'])
ws=[d for d in detail if d['tag']=='wrong_status']
print('\nwrong_status n=',len(ws),'status pairs:',collections.Counter(d['status'] for d in ws).most_common(8))
```