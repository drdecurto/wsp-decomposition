```python
# Classify s4 wrong answers and key orders
def classify(x):
    try: m=json.loads(x['response'])
    except: return 'parse'
    gd=json.loads(byid.loc[x['id'],'gold_response'])['answer']
    out=[]
    for k,gv in gd.items():
        mv=m.get('answer',{}).get(k) if isinstance(m.get('answer'),dict) else None
        if mv is None: out.append('missing');continue
        mf=tofr(mv)
        if mf is None: out.append('expr');continue
        gf=tofr(gv)
        out.append('ok' if mf==gf else 'dec_close' if abs(float(mf)-float(gf))<=1e-3*max(1,abs(float(gf))) else 'wrong')
    return 'expr' if 'expr' in out else 'wrong' if 'wrong' in out else 'dec_close' if 'dec_close' in out else 'missing' if 'missing' in out else 'ok'
print(collections.Counter(classify(x) for x in s4 if x['failure']=='wrong_answer'))
print(collections.Counter(x['response'][:12].replace('\n','').replace(' ','') for x in s4).most_common(5))
for x in [x for x in s4 if x['failure']=='wrong_answer' and classify(x)=='wrong'][:4]:
    print(x['response'][:300].replace('\n','\\n'),'| GOLD',json.loads(byid.loc[x['id'],'gold_response'])['answer'])
```