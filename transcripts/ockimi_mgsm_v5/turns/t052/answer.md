```python
# Hypothesis: variable ids was overwritten during token inspection; restore transfer ids and construct the sweep deterministically.
transfer_ids=json.load(open('transfer512_ids.json'))
old_sweep=set(json.load(open('sweep1_ids.json')))
ru_tr=[i for i in transfer_ids if byid[i]['language']=='ru']
controls_tr=[i for i in transfer_ids if byid[i]['language']!='ru']
controls_sel=[]
for lang in ['bn','de','en','es','fr','ja','sw','te','th','zh']:
 pool=[i for i in controls_tr if byid[i]['language']==lang]
 take=8 if lang in ['sw','te'] else 4
 controls_sel += pool[:take]
# 52 controls to make 48 RU + 52 controls +28 practice =128
for i in controls_tr:
 if len(controls_sel)>=52: break
 if i not in controls_sel: controls_sel.append(i)
practice_ru=[r['id'] for r in rows if r['split']=='practice' and r['language']=='ru']
p5e=loadgen(5,'edited'); p5o=loadgen(5,'original')
pr=[i for i in practice_ru if i in p5e and not p5e[i]['correct']]
pr += [i for i in practice_ru if i not in pr and i in p5e and p5e[i]['correct']]
sel2=ru_tr+controls_sel+pr[:28]
print('sizes',len(ru_tr),len(controls_sel),len(pr),'total',len(sel2),Counter(byid[i]['language'] for i in sel2),Counter(byid[i]['split'] for i in sel2))
json.dump(sel2,open('sweep2_ids.json','w'),indent=2)
print('practice residual included',sum(i in p5e and not p5e[i]['correct'] for i in sel2),'transfer n',sum(byid[i]['split']=='transfer' for i in sel2))
```