```python
# Remaining boundary failures at s2
with open('notes.md','a') as f: f.write("""
- E2 = ablate/flip down_proj cols of '?'-writer neurons L30 n10611, L31 n7425, L35 n7402 (found via d=null-"? lens, pass5). Pass6 sweep (sweep_e2.json, 64 bnd+64 other dev): a=.5 +0, a=1 +1.6, a=2 +7.0+-2.3 (9 w->r, 0 r->w), a=3 +7.0. boundary 20->34%, other views unchanged.
""")
g6=[json.loads(l) for l in open('gen_6_s2.jsonl')]
bf=[x for x in g6 if x['view']=='boundary' and x['failure']]
print(collections.Counter(x['failure'] for x in bf))
for x in bf[:8]: print(x['failure'],x['family'],repr(x['response'][:230]),'| gold',P[x['id']]['gold_response'][:150])
```