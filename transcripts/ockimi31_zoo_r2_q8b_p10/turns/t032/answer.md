```python
# Classify dominant answer failures and dose-response transitions; inspect prompt contract and gold formatting.
import json, os, re, collections, fractions, pandas as pd, numpy as np
prac=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
pby={r['id']:r for r in prac}
print('stats',open('$WSP_ROOT/wsp/practice/stats.json').read()[:1500])
r0=next(r for r in prac if r['view']=='base' and r['language']=='en')
print('PROMPT',json.dumps(r0['prompt'],ensure_ascii=False)[:2400])
print('WORLD',r0['world'],'GOLD',r0['gold_response'][:1000])
def loadgen(s): return {r['id']:r for r in map(json.loads,open(work+'/'+s))}
g0=loadgen('gen_6_original.jsonl'); g4=loadgen('gen_6_s4.jsonl'); g2=loadgen('gen_6_s2.jsonl')
for name,g in [('orig',g0),('a2',g2),('a4',g4)]:
    dec=arith=other=0; ex=[]
    for r in g.values():
        if r['failure']=='wrong_answer':
            try: resp=json.loads(r['response'])
            except: continue
            vals=list((resp.get('answer') or {}).values())
            if any(isinstance(x,str) and re.fullmatch(r'-?\d+\.\d+(?:e[+-]?\d+)?',x,re.I) for x in vals): dec+=1
            else: arith+=1
    print(name,'wrong answer decimal',dec,'nondecimal',arith)
print('\nTransitions a4:')
for r in g0.values():
    s=g4[r['id']]
    if r['correct']!=s['correct'] or (not r['correct'] and r['failure']!=s['failure']):
        print(r['id'],r['language'],r['view'],r['family'],r['failure'],'->',s['failure'],s['correct'])
print('\nBoundary examples original/a4:')
n=0
for r in g0.values():
    s=g4[r['id']]
    if r['view']=='boundary' and (r['correct']!=s['correct']):
        p=pby[r['id']]
        print('\n',r['language'],r['family'],'gold',p['gold_response'][:500])
        print('orig',r['response'][:600]); print('a4',s['response'][:600]); n+=1
        if n>=3: break
```