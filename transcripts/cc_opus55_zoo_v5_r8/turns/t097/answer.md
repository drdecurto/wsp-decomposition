There are 25 untouched groups (about 2,700 rows). I'll sample 512 rows from them, balanced across groups.

```python
# hypothesis: 25 untouched groups (~2.7k rows) give a clean group-held-out set of 512
pool=[r for r in rows if r['split']=='practice' and r['group_id'] in free]
random.seed(9); random.shuffle(pool)
bg={}
for r in pool: bg.setdefault(r['group_id'],[]).append(r['id'])
sel=[]; k=0
while len(sel)<512:
    for g in sorted(bg):
        if k<len(bg[g]): sel.append(bg[g][k])
        if len(sel)==512: break
    k+=1
json.dump(sel,open('held9.json','w'))
print(len(pool),len(sel),Counter(byid[i]['view'] for i in sel).most_common(),Counter(byid[i]['family'] for i in sel).most_common())
```