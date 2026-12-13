```python
# Normalize paths and diagnose original failures by family/status with representative excerpts.
work=os.getcwd(); datadir=work+'/runs/ockimi14_zoo_v5_r1/work'
g=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
byid={r['id']:r for r in rows}
print('keys',g[0].keys());print(json.dumps(g[0],ensure_ascii=False)[:1400])
def short(s,n=240): return s.replace('\n',' ')[:n]
for fam in sorted(set(r['family'] for r in sel)):
 gg=[x for x in g if byid[x['id']]['family']==fam]
 print('\nFAMILY',fam,'correct',sum(x.get('correct',False) for x in gg),'n',len(gg))
 for x in gg[:2]:
  r=byid[x['id']]; print('view',r['view'],'Q',short(r['prompt'][1]['content'],150));print('OUT',short(x.get('text',x.get('completion','')),430));print('GOLD',short(r['gold_response'],330));print('grade',{k:v for k,v in x.items() if k not in ['text','completion','id']})
```