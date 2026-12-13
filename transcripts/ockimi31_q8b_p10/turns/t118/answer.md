```python
# Separate mathematical errors from pure JSON/rational-format errors; this determines whether a formatting circuit can repair the dominant failures.
from fractions import Fraction
def numeq(a,b):
    if isinstance(a,(int,float)) and isinstance(b,(int,float)):
        return a==b
    try:
        if isinstance(a,(int,float)): a=repr(a)
        if isinstance(b,(int,float)): b=repr(b)
        return Fraction(str(a))==Fraction(str(b))
    except: return False
def compare_resp(r):
    try: o=json.loads(r['response']); g=json.loads(prac[r['id']]['gold_response'])
    except: return 'parse'
    out=[]
    for key in ['status','answer','facts']:
        if key=='status':
            if o.get(key)!=g.get(key): out.append('status')
        else:
            oo=o.get(key); gg=g.get(key)
            if not isinstance(oo,dict) or set(oo)!=set(gg): out.append(key+'_keys')
            elif any(not numeq(oo[k],gg[k]) for k in gg): out.append(key+'_values')
            elif any(type(oo[k])!=type(gg[k]) for k in gg): out.append(key+'_types')
    return ','.join(out) or 'only_other'
for fail in ['wrong_answer','wrong_facts']:
    rs=[r for r in base if r['failure']==fail]
    print(fail,len(rs),collections.Counter(compare_resp(r) for r in rs).most_common(15))
# correct computation under float tolerance among wrong answers
def close_resp(r):
    try: o=json.loads(r['response']); g=json.loads(prac[r['id']]['gold_response'])
    except: return False
    for sec in ['answer','facts']:
        if set(o.get(sec,{}))!=set(g[sec]): return False
        for k in g[sec]:
            try:
                if not math.isclose(float(o[sec][k]),float(g[sec][k]),rel_tol=2e-3,abs_tol=2e-3): return False
            except: return False
    return o.get('status')==g['status']
print('wrong answers approximately mathematically correct',sum(close_resp(r) for r in base if r['failure']=='wrong_answer'),'/',sum(r['failure']=='wrong_answer' for r in base))
print('wrong facts approximately mathematically correct',sum(close_resp(r) for r in base if r['failure']=='wrong_facts'),'/',sum(r['failure']=='wrong_facts' for r in base))
# Exact token ids at null decisions
for ii,j in [(0,235),(1,242),(3,290),(4,288)]:
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]; pos=j+3
    print(ii,'actual id',ids[j],repr(tok.decode([ids[j]])),'topids',[(int(t),repr(tok.decode([int(t)])),float(l)) for t,l in zip(TI[ii,pos,:3],TL[ii,pos,:3])])
```