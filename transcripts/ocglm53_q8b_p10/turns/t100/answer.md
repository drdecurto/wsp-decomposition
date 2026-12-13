Crucial result: **F2 (instruction to compute first, same key order) gives ZERO gain, while pure key-reorder E/H gives +5 to +12 points.** The mechanism is positional: answer written before any computation exists in context. H (explanation 2nd) is best (27.2%). Interestingly, in H the correct answer value usually does NOT appear in the explanation — so the mechanism is not simple "copy from explanation". Let me read actual responses to understand before designing the edit.```python
# READ H/E/A responses on same problems to understand the reorder mechanism; family breakdown of value-correct
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
meta=json.load(open(W+'/pv2b_meta.json'))
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
for r,m in zip(g4,meta): r['v']=m['v']; r['fam']=m['family']; r['gs']=m['status']
byidv=collections.defaultdict(dict)
for r in g4: byidv[r['id']][r['v']]=r
def to_frac(v):
    if isinstance(v,bool): return None
    if isinstance(v,(int,float)): return Fraction(str(v))
    if isinstance(v,str):
        try: return Fraction(v.strip())
        except: return None
def veq(mv,gv):
    g=to_frac(gv); return to_frac(mv)==g if g is not None else str(mv)==str(gv)
# family x variant value-correct
vc=collections.defaultdict(lambda:[0,0])
for r in g4:
    if r['gs']!='solved': continue
    m=None
    try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
    except: continue
    g=json.loads(prac[r['id']]['gold_response'])
    if m and isinstance(m.get('answer'),dict) and set(m['answer'])==set(g['answer']):
        ok=all(veq(m['answer'][k],g['answer'][k]) for k in g['answer'])
    else: ok=False
    vc[(r['v'],r['fam'])][0]+=ok; vc[(r['v'],r['fam'])][1]+=1
print('== value-correct by variant x family ==')
fams=sorted(set(f for _,f in vc))
print('      '+' '.join(f'{f[:8]:>9}' for f in fams)+'   TOT')
for v in ['A','E','H','F2']:
    print(f'  {v}: '+' '.join(f'{vc[(v,f)][0]:>4}/{vc[(v,f)][1]:<4}' for f in fams)+f'  {sum(vc[(v,f)][0] for f in fams)}/{sum(vc[(v,f)][1] for f in fams)}')
# print triples where H correct but A wrong, 3 examples; and one where both wrong
shown=0
for pid,d in byidv.items():
    if shown>=3: break
    ra,rh=d['A'],d['H']
    if rh['gs']!='solved': continue
    def valok(r):
        try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
        except: return None
        g=json.loads(prac[pid]['gold_response'])
        if not isinstance(m.get('answer'),dict) or set(m['answer'])!=set(g['answer']): return None
        return all(veq(m['answer'][k],g['answer'][k]) for k in g['answer'])
    if valok(rh) and not valok(ra):
        g=json.loads(prac[pid]['gold_response'])
        print('='*100)
        print('FAM',rh['fam'],'LANG',rh['language'],'VIEW',rh['view'],'| gold ans',g['answer'],'| user:',prac[pid]['prompt'][-1]['content'][:150].replace(chr(10),' '))
        print('--- A response:'); print(ra['response'][:600])
        print('--- H response:'); print(rh['response'][:700])
        shown+=1
```