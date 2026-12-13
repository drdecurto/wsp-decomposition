```python
# Hypothesis: a dose sweep centered slightly above x3 will distinguish further label repair from over-intervention; select 128 mostly unseen residual/transition cases with non-Russian controls.
# Use 96 transfer Russian rows' contexts unavailable? transfer has only 48; combine all 48 transfer RU + 52 practice RU not in first sweep + 28 controls =128.
old_sweep=set(json.load(open('sweep1_ids.json')))
ru_tr=[i for i in ids if byid[i]['language']=='ru']
ru_pr_unseen=[r['id'] for r in rows if r['split']=='practice' and r['language']=='ru' and r['id'] not in old_sweep]
# There are no unused practice Russian if first sweep used all 100, so reuse only 52 informative practice cases; the other 76 rows are unseen transfer.
# Build 48 transfer RU + 48 transfer non-RU controls +32 practice RU residuals/controls =128.
controls_tr=[i for i in ids if byid[i]['language']!='ru']
# stratified deterministic selection of 48 controls across 10 languages
controls_sel=[]
for lang in ['bn','de','en','es','fr','ja','sw','te','th','zh']:
 pool=[i for i in controls_tr if byid[i]['language']==lang]
 take=5 if lang in ['sw','te'] else 4
 controls_sel += pool[:take]
# top up to 48
for i in controls_tr:
 if len(controls_sel)>=48: break
 if i not in controls_sel: controls_sel.append(i)
practice_ru=[r['id'] for r in rows if r['split']=='practice' and r['language']=='ru']
# prioritize residuals in broad pass5 and add stable correct cases as harm controls
p5e=loadgen(5,'edited'); p5o=loadgen(5,'original')
pr=[i for i in practice_ru if i in p5e and not p5e[i]['correct']]
pr += [i for i in practice_ru if i not in pr and i in p5e and p5e[i]['correct']]
sel2=(ru_tr+controls_sel+pr)[:128]
# Ensure exactly and record composition.
print(len(ru_tr),len(controls_sel),len(pr),'total',len(sel2),Counter(byid[i]['language'] for i in sel2),Counter(byid[i]['split'] for i in sel2))
json.dump(sel2,open('sweep2_ids.json','w'),indent=2)
print('practice residual included',sum(i in p5e and not p5e[i]['correct'] for i in sel2),'transfer n',sum(byid[i]['split']=='transfer' for i in sel2))
```