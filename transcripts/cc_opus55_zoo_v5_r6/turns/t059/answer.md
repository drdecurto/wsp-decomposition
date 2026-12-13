```python
# record + remaining boundary fact failures at E3 s1
import shutil
with open('notes.md','a') as f: f.write("""
- E3 = E2 flipped cols (col=-orig) + n10611 col += beta*unit(nw*(WU[null]-WU[' "'])) (direct +9.3 logit at miss act, +0.5 at ctrl). Pass7 sweep same set: a=.75 +6.2, a=1 +9.4+-2.6 (12 w->r, 0 r->w), 1.5/2 same plateau. boundary 20->39%. saved as edited (a=1), copied best_e3/.
""")
shutil.copytree('edited','best_e3',dirs_exist_ok=True)
g7=[json.loads(l) for l in open('gen_7_s1.jsonl')]
c=collections.Counter()
for x in g7:
    if x['view']=='boundary' and x['failure']=='wrong_facts':
        r=x['response']; c['"null"']+=('"null"' in r); c['"?"']+=bool(re.search(r':\s*"\?"',r)); c['null']+=bool(re.search(r':\s*null',r))
        if c['other']<4 and not re.search(r':\s*null|"null"',r): print(repr(r[:200]),'| gold',P[x['id']]['gold_response'][:120]); c['other']+=1
print(c)
```