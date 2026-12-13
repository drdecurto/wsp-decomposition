```python
# Hypothesis: shared low-rank directions and layer norms identify a stronger early/mid-layer edit than the ineffective late-layer candidates.
print(open('rank1_consensus.csv').read()[:8000])
print('\nadapter cosines\n',open('adapter_cosines.csv').read()[:5000])
print('\nnorm head/tail')
n=pd.read_csv('adapter_norms_v2_mined.csv'); print(n.head(20).to_string(index=False)); print(n.columns, n.shape)
print('\ncandidate info')
for f in glob.glob('candidate*_info.json'): print(f,open(f).read())
# compact taxonomy of baseline response numeric representations
import ast
stats=collections.Counter(); byfam=collections.defaultdict(collections.Counter)
for g in O:
 r=rows[g['id']]; p=None
 try:p=json.loads(g['response'])
 except: pass
 gold=json.loads(r['gold_response'])
 if not g['correct']:
  typ=g['failure']
  if p and isinstance(p.get('answer'),dict) and p['answer']:
   vals=list(p['answer'].values())
   if any(isinstance(x,float) or (isinstance(x,str) and re.fullmatch(r'-?\d+\.\d+',x)) for x in vals): typ+=' decimal_answer'
   elif any(isinstance(x,int) for x in vals): typ+=' int_answer'
   if p.get('answer')==gold.get('answer'): typ+=' answer_equal?'
  stats[typ]+=1; byfam[r['family']][typ]+=1
print('\ntaxonomy',stats)
print('family N correct failures')
for f,c in byfam.items():
 gs=[g for g in O if g['family']==f]; print(f,len(gs),sum(g['correct'] for g in gs),c)
```