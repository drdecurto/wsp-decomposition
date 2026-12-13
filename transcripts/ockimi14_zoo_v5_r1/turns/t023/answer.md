```python
# Candidate B: apply the full rank-16 v4c_s1 updates in the same 8 tensors (without seed averaging),
# to distinguish consensus denoising from insufficient rank/strength.
# Save A first so it can be restored exactly.
os.makedirs(datadir+'/candidate_A_tensors',exist_ok=True)
for nm in edited():
 torch.save(load(nm),datadir+'/candidate_A_tensors/'+nm+'.pt')
# A is original + mean delta. B is original + single-seed delta, equivalent to A scaled up on consensus but retaining noise.
manifestB={'candidate':'B_top8_v4c_s1','tensors':[]}
for rec in json.load(open(datadir+'/candidate_A.json'))['tensors']:
 nm=rec['name']; orig=load_original(nm); delta=adapter_delta('sftv4c_14b_s1',nm)
 save_edit(nm,orig+delta)
 manifestB['tensors'].append({'name':nm,'rank':16,'relative_delta_frobenius':float(delta.norm()/orig.norm())})
 del orig,delta
json.dump(manifestB,open(datadir+'/candidate_B.json','w'),indent=2)
print('B relative',[(x['name'],round(x['relative_delta_frobenius'],5)) for x in manifestB['tensors']])
# Build compact logit lens for final down_proj to inspect exact-format features without running model.
# For each adapter, residual directions B are projected through final RMSNorm approximated identity and lm_head.
# Only relative alignment to token unembeddings is inspected (diagnostic, not claimed causal).
H=load_original('lm_head.weight') # allowed to read, forbidden to edit
normw=load_original('model.norm.weight')
# normalize columns of H by residual direction norms for cosine readout
ids={s:tok.encode(s,add_special_tokens=False).ids for s in cands}
print('single token ids',{s:v for s,v in ids.items() if len(v)==1})
# use raw H direction cosine (RMSNorm weights are near O(1), include them)
Hn=H*normw.unsqueeze(0)
Hnorm=Hn.norm(dim=0)
for l in [39,38,35,29,20,13]:
 nm=f'model.layers.{l}.mlp.down_proj.weight'
 B,A,sc=adapter_factors('sftv4c_14b_s1',nm)
 D=(Hn.T@B)/Hnorm.unsqueeze(1)/B.norm(dim=0).unsqueeze(0) # vocab x rank cosine
 toks=['/','.','null','0','1','2','3','4','5','6','7','8','9']
 vals={t:float(D[ids[t][0]].abs().max()) for t in toks if len(ids[t])==1}
 print('layer',l,'max token cosines', {k:round(v,4) for k,v in vals.items()},'B norm',round(float(B.norm()),3))
 del B,A,D
 del H,Hn,Hnorm,normw;gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
open(datadir+'/notes.md','a').write('\nA saved under candidate_A_tensors. B uses full single v4c_s1 rank16 in same eight tensors.\n')
```