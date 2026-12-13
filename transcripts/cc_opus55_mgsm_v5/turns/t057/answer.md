```python
# Save A+B as best_2; notes; build 512 held-out confirm set (practice items not in diag)
shutil.copytree('edited','best_2',dirs_exist_ok=True)
open('notes.md','a').write("""
## Finding 2: L34/228 and L35/3300 suppress the 'Answer' token by ~4.5 logits each at the final-line start in ALL languages (inactive mid-reasoning, ctl contrib ~0).
- EDIT B: project those columns off centered gF*WU[Answer] (rel change ~0.4). A+B saved in best_2.
- Sweep pass5 (10 format-failure rows + 118 random non-diag non-ru): fmt rows 0->4/6/8 at s0.5/1/2; random 86->88/87/90 (r2w 1-2). Remaining fmt failures: '**Answer: N**' bold lines, fractions.
""")
held_all=[x['id'] for x in pr if x['id'] not in diag_ids]
conf=list(rng.choice(held_all,512,replace=False)); json.dump(conf,open('confirm_ids.json','w'))
print(len(held_all), collections.Counter(byid[i]['language'] if i in byid else 'x' for i in conf).most_common(3))
```