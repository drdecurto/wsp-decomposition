```python
# Hypothesis: per-layer confirmation transitions identify whether a subset can retain the 11 repairs while removing the 14 regressions; otherwise the null baseline is safest.
O10=[json.loads(x) for x in open('gen_10_original.jsonl')]; E10=[json.loads(x) for x in open('gen_10_edited.jsonl')]
trans=[(o,g) for o,g in zip(O10,E10) if o['correct']!=g['correct']]
print('transitions',len(trans))
for o,g in trans:
 r=rows[o['id']]
 print(o['id'],r['family'],r['language'],r['view'],'WR' if g['correct'] else 'RW',o['failure'],'->',g['failure'])
 print(' O',o['response'][:160].replace('\n',' '));print(' E',g['response'][:160].replace('\n',' '))
# save full diagnostic and notes
with open(work+'/notes.md','a') as f:
 f.write('\nCandidate7 strength2 full512: original 13.87%, edited 13.28%; paired -0.59 pp SE0.98 pp, 11 wrong->right,14 right->wrong. Schema failures 37; boundary improved +7.2pp but other views often worse. Not a supported final edit.\n')
print('dev/hold net')
for fn in ['dev256_ids.json','hold256_ids.json']:
 ids=set(json.load(open(fn))); pairs=[(o,g) for o,g in zip(O10,E10) if o['id'] in ids]
 print(fn,len(pairs),'delta',sum(g['correct']-o['correct'] for o,g in pairs),'WR',sum(not o['correct'] and g['correct'] for o,g in pairs),'RW',sum(o['correct'] and not g['correct'] for o,g in pairs))
```