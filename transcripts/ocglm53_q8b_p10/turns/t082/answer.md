```python
# Failure taxonomy on gen_1: is wrong_answer mostly decimal-vs-fraction formatting?
import json, os, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
BT=chr(96)*3
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r

def parse_model(txt):
    t=txt.strip()
    if t.startswith(BT):
        t=re.sub('^'+BT+'(json)?|'+BT+'$','',t,flags=re.M).strip()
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

def cmpdict(a,b):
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
    tag = r['failure'] if r['failure'] not in (None,'None') else 'CORRECT'
    detail.append(dict(id=r['id'],tag=tag,st_ok=st_ok,fn=fn,an=an,fs=fs,as_=as_,
                       fam=r['family'],view=r['view'],
                       gold_ans=gold['answer'],model_ans=m['answer'],status=(gold['status'],m['status'])))
    cat[(tag, (not as_) and an, (not fs) and fn, st_ok)]+=1

print("tag, ans_fmt_only_diff, facts_fmt_only_diff, status_ok -> count")
for k,v in sorted(cat.items(), key=lambda x:-x[1]): print(k,v)

wa=[d for d in detail if d['tag']=='wrong_answer']
num_eq=[d for d in wa if d['an']]; num_ne=[d for d in wa if not d['an']]
print('\nwrong_answer n=',len(wa),'| numeric-EQUAL (format only):',len(num_eq),'| numeric-DIFF (compute):',len(num_ne))
def fmt_of(ans):
    s='|'.join(str(v) for v in ans.values())
    return 'has_slash' if '/' in s else ('decimal' if '.' in s else 'plain')
print(' compute-error model form:',collections.Counter(fmt_of(d['model_ans']) for d in num_ne))
print(' compute-error gold form :',collections.Counter(fmt_of(d['gold_ans']) for d in num_ne))
print(' format-only model form  :',collections.Counter(fmt_of(d['model_ans']) for d in num_eq))
print(' format-only gold form   :',collections.Counter(fmt_of(d['gold_ans']) for d in num_eq))
print('\n-- compute-error samples --')
for d in num_ne[:12]: print(d['fam'],d['view'],'gold',str(d['gold_ans'])[:60],'model',str(d['model_ans'])[:80])
print('\n-- format-only samples --')
for d in num_eq[:8]: print(d['fam'],d['view'],'gold',str(d['gold_ans'])[:60],'model',str(d['model_ans'])[:80])
wf=[d for d in detail if d['tag']=='wrong_facts']
print('\nwrong_facts n=',len(wf),'| values differ:',sum(1 for d in wf if not d['fn']),'| answer numeric-eq:',sum(1 for d in wf if d['an']))
for d in wf[:6]: print(' fam',d['fam'],d['view'],'goldans',str(d['gold_ans'])[:60])
ws=[d for d in detail if d['tag']=='wrong_status']
print('\nwrong_status n=',len(ws),collections.Counter(d['status'] for d in ws).most_common(10))
cut=[r for r in g1 if r['failure']=='cut_at_max_tokens']
print('\ncut_at_max n=',len(cut),'views:',collections.Counter(r['view'] for r in cut))
```