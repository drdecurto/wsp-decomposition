On held-out groups, strength 1 is best: +12.5 ± 3.5 points (19 wrong→right, 3 right→wrong). Strengths 1.25 and 1.5 are slightly worse and cut more responses at the token limit, so I keep strength 1. I'll now break down the remaining wrong answers under the edit to see what is left to target.

```python
# hypothesis: under edit#3 some wrong_answer are still decimal/rounding (fixable output-format issue) vs genuine math
with open('notes.md','a') as f:
    f.write("- PASS5 sweep HELD-OUT practice (held_sweep_ids.json): orig 0.125; rel1 0.250 (+0.125+-0.035, 19/3); 1.25 0.219; 1.5 0.219 -> keep strength 1 (EDIT#3)\n")
e5=L('gen_5_s1.jsonl')+s1
cat=Counter(); dec=[]
for r in e5:
    if r['failure']!='wrong_answer': continue
    g=json.loads(rows[r['id']]['gold_response'])['answer']; p=(pj(r['response']) or {}).get('answer',{})
    for kk,gv in g.items():
        pv=p.get(kk) if isinstance(p,dict) else None
        gf,pf=fr(gv),fr(pv) if pv is not None else None
        if pv is None: cat['missing']+=1
        elif pf is None: cat['unparsable']+=1
        elif pf==gf: cat['eq']+=1
        elif abs(float(pf)-float(gf))<=1e-3*max(1,abs(float(gf))): cat['rounded']+=1; dec.append((gv,pv))
        else: cat['wrong']+=1
print(cat, dec[:8])
print(Counter(r['family'] for r in e5 if r['failure']=='wrong_answer'))
```