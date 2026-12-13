```python
# Build a sparse, gated L32-neuron edit: amplify its null-preferring output direction without adding a global residual direction.
L=32;j=9840; nm=f'model.layers.{L}.mlp.down_proj.weight'; orig=load_original(nm); v=orig[:,j].clone()
Dnull=U[2921]-U[30]
print('v norm',v.norm().item(),'v dot D',v@Dnull,'cos',torch.nn.functional.cosine_similarity(v,Dnull,dim=0).item())
# Compare candidate constructions' direct logit effect at observed activations 20-35, and norm relative to column.
for typ,delta in [
 ('scale',.25*v),
 ('outdir',1.5*Dnull/Dnull.norm()*v.norm()/Dnull.norm()), # placeholder equal 1.5v direction scaling
 ('addD',4.0*Dnull/Dnull.norm()),
 ('replace',Dnull*(v@Dnull)/(Dnull@Dnull)-v)]:
 print(typ,'dnorm',delta.norm().item(),'dD',delta@Dnull,'activation logit delta at 28',28*(delta@Dnull)*1) # pre-norm approximate
# Existing col has strong D component but also broad semantic content. safest amplify only D projection, retaining other behavior.
vp=Dnull*(v@Dnull)/(Dnull@Dnull)
print('projection norm',vp.norm(),'fraction',vp.norm()/v.norm())
# gate specificity: compare activations by expected output token at q null versus random response positions and question-mark source positions.
A=A32
for i,q in nullpos:
 print('null row',i,q,'act',A[i,q,j])
# identify generation wrong null rows in g1 to size sample; all wrong_facts with ? and needs clarification
fixrows=[]
for r in g1:
 try:p=json.loads(r['response'])
 except:continue
 g=json.loads(prac[r['id']]['gold_response'])
 if g['status']=='needs_clarification' and p.get('status')=='needs_clarification':
  miss=[k for k,v in g['facts'].items() if v is None and p.get('facts',{}).get(k) is not None]
  if miss:fixrows.append((r,miss))
print('fixable missing fact rows',len(fixrows),collections.Counter(r['family'] for r,m in fixrows),collections.Counter(r['view'] for r,m in fixrows))
for r,miss in fixrows[:10]:print(r['id'],miss,str(json.loads(r['response'])['facts'])[:180])
```