```python
# Hypothesis: x6 generalizes strongly (+5.66pp), but six regressions should be checked against numerical repeat noise and against x3 before the last pass.
o9,e9=loadgen(9,'original'),loadgen(9,'edited')
print('R->W x6')
for i in o9:
 if o9[i]['correct'] and not e9[i]['correct']:
  print(byid[i]['language'],byid[i]['group_id'],byid[i]['split'],'gold',byid[i]['answer_number'],'newfail',e9[i]['failure'],'orig',repr(o9[i]['response'][-100:]),'edit',repr(e9[i]['response'][-130:]))
print('\nW->R categories',Counter((byid[i]['language'],o9[i]['failure']) for i in o9 if not o9[i]['correct'] and e9[i]['correct']))
print('R->W categories',Counter((byid[i]['language'],e9[i]['failure']) for i in o9 if o9[i]['correct'] and not e9[i]['correct']))
# Compare x6 cases against prior original/edited runs where available; identify exact repeat instability.
for i in o9:
 if o9[i]['correct'] and not e9[i]['correct']:
  prev=[]
  for k in [1,5,6,8]:
   for wh in ['original','edited']:
    fn=f'gen_{k}_{wh}.jsonl'
    if os.path.exists(fn):
     z=loadgen(k,wh)
     if i in z: prev.append((k,wh,z[i]['correct'],z[i]['failure']))
  print('history',byid[i]['language'],byid[i]['group_id'],prev)
# Save x6 candidate and notes.
if os.path.exists('candidate_label_v1_x6_confirmed'): shutil.rmtree('candidate_label_v1_x6_confirmed')
shutil.copytree('edited','candidate_label_v1_x6_confirmed')
with open('notes.md','a') as f:
 f.write('\nPass9 fresh broad x6: original 346/512=.6758, edited 375/512=.7324; paired +.0566 SE .0123, 35 W->R, 6 R->W. no_answer 33->2, wrong 115->120, cut 16->14. ru .417->.833. Candidate archived x6_confirmed.\n')
```