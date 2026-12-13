```python
# Hypothesis: baseline diagnosis needs original generations on a balanced practice subset (groups 0-45 x 11 langs = 506).
prac=[r for r in rows if r['split']=='practice']
byid={r['id']:r for r in rows}
diag=[r['id'] for r in prac if r['item']<46]
print(len(diag))
json.dump(diag,open(W+'/diag_ids.json','w'))
open(W+'/notes.md','w').write("# Notes\n- diag set: practice items 0-45 (506 rows) in diag_ids.json; held-out confirm: items 46-99.\n")
```