The remaining format failures are scattered, with no single cause:
- invalid JSON from LaTeX backslashes (`\geq`, `\frac`) and an unquoted arithmetic expression;
- a few responses that drop or flatten the `answer` key;
- one numeric loop.

Wrong answers (74) still dominate. Next I'll check whether more strength helps, using 128 fresh problems from the held-out practice groups. Relative strengths 1 / 1.25 / 1.5 correspond to consensus a = 4 / 5 / 6.

```python
# hypothesis: dose-response continues above a=4; test on fresh held-out practice groups (not used for any choice so far)
byh=defaultdict(list)
for r in prac:
    if r['group_id'] in held: byh[(r['family'],r['view'])].append(r['id'])
random.seed(11); hs=[]
kh=sorted(byh)
while len(hs)<128:
    for kk in kh:
        if len(hs)<128: hs.append(random.choice(byh[kk]))
json.dump(hs,open('held_sweep_ids.json','w'))
len(set(hs)), Counter(rows[i]['view'] for i in hs).most_common(3)
```