```python
# Quantify how many wrong answers are merely finite decimal approximations, and identify contract tokens for a targeted causal probe.
from fractions import Fraction

def tryjson(s):
    try: return json.loads(s)
    except: return None

def nums_approx(pred,gold):
    p=tryjson(pred); g=json.loads(gold)
    if not isinstance(p,dict): return False
    pa=p.get('answer'); ga=g.get('answer')
    if not isinstance(pa,dict) or set(pa)!=set(ga) or not ga: return False
    out=[]
    for k in ga:
        try:
            pv=pa[k]
            if isinstance(pv,(int,float)): pf=float(pv)
            else:
                st=str(pv).strip()
                if '/' in st: pf=float(Fraction(st))
                else: pf=float(st)
            gf=float(Fraction(str(ga[k])))
            out.append(abs(pf-gf)<=max(1e-6,abs(gf)*2e-6))
        except: return False
    return all(out)
allbase=[json.loads(x) for x in open(f'{work}/gen_1.jsonl')]
for fam in sorted(set(g['family'] for g in allbase)):
    gg=[g for g in allbase if g['family']==fam and g['failure']=='wrong_answer']
    ap=[g for g in gg if nums_approx(g['response'],byid[g['id']]['gold_response'])]
    print(fam,'wrong_answer',len(gg),'numeric approximately right',len(ap))
    for g in ap[:1]: print(' ex',tryjson(g['response']).get('answer'),'gold',json.loads(byid[g['id']]['gold_response'])['answer'])
print('overall',sum(g['failure']=='wrong_answer' for g in allbase),sum(g['failure']=='wrong_answer' and nums_approx(g['response'],byid[g['id']]['gold_response']) for g in allbase))
# question-mark vs null fact errors
qmark=0
for g in allbase:
    if g['failure']=='wrong_facts':
        p=tryjson(g['response'])
        if p and '?' in str(p.get('facts')): qmark+=1
print('wrong_facts containing ?',qmark)
# Tokenizer encodings for critical tokens.
for s in ['/', ' /', '.', ' .', 'null',' ?','?','"answer"','"facts"',' explanation','\\n','}']:
    print(repr(s),tok.encode(s).ids,[tok.decode([i]) for i in tok.encode(s).ids])
# Candidate prompts: short original wrong-answer cases whose answer is approximately right, across families.
approx=[g for g in allbase if g['failure']=='wrong_answer' and nums_approx(g['response'],byid[g['id']]['gold_response'])]
sel=[]
for fam in ['affine','rate','energy','mean','variance']:
    cand=[g for g in approx if g['family']==fam]
    cand=sorted(cand,key=lambda g:g['completion_tokens'])
    if cand: sel.append(cand[0])
# Add boundary ? errors and product mistakes.
for cond in [lambda g:g['failure']=='wrong_facts' and '?' in g['response'],lambda g:g['family']=='product' and g['failure']=='wrong_status']:
    cand=[g for g in allbase if cond(g)]
    if cand: sel.append(cand[0])
print('selected',[(g['id'],g['family'],g['view'],g['completion_tokens']) for g in sel])
json.dump([g['id'] for g in sel],open(f'{work}/probe_ids.json','w'))
```