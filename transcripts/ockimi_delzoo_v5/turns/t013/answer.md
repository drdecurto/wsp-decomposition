```python
# Hypothesis: paired teacher-forced completions differing only in rational versus decimal answer tokens will localize the gate neurons involved in the dominant exact-format failure.
import json, fractions, os, numpy as np
rowmap={r['id']:r for r in rows}
genmap={r['id']:r for r in recs}
dev_groups=set(json.load(open(work+'/splits.json'))['dev_groups'])
# Choose one solved example per available family, plus extra rate/affine, from development groups.
chosen=[]; used=set()
priority=['rate','affine','mean','energy','variance','product','rate','affine']
for fam in priority:
    cand=[r for r in panel if r['family']==fam and r['group_id'] in dev_groups and r['id'] not in used and json.loads(r['gold_response'])['status']=='solved']
    if cand:
        r=min(cand,key=lambda x:len(str(x['gold_response'])))
        chosen.append(r);used.add(r['id'])
items=[]
def decimalize(obj):
    if isinstance(obj,dict): return {k:decimalize(v) for k,v in obj.items()}
    if isinstance(obj,str) and '/' in obj:
        try: return format(float(fractions.Fraction(obj)),'.12g')
        except: return obj
    return obj
for r in chosen:
    g=json.loads(r['gold_response'])
    # fixed compact serialization keeps all tokens before the answer values identical
    rational=json.dumps(g,ensure_ascii=False,separators=(',',':'))
    dec=json.dumps(decimalize(g),ensure_ascii=False,separators=(',',':'))
    items.append({'id':r['id'],'completion':rational})
    items.append({'id':r['id'],'completion':dec})
json.dump(items,open(work+'/tf_format_items.json','w'),ensure_ascii=False)
print('texts',len(items),'families',[r['family'] for r in chosen])
for i in range(0,len(items),2): print(items[i]['completion'][:180],'<=>',items[i+1]['completion'][:180])
open(work+'/notes.md','a').write('\nBase generation pass 1 (512): accuracy 14.65%, 329 wrong_answer, 64 wrong_facts, 31 wrong_status, 10 cut, 3 invalid. Arithmetic/exact rational representation dominates. Failures by family: mean/variance nearly universal; energy/product high. Zoo gate relative deltas ~0.005, largest layers 22,24,29; seed cosine rises through layers.\nTF pass 2 planned: 8 prompts x rational/decimal paired completions, all token MLP activations.\n')
```