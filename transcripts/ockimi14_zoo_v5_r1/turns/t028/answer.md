```python
# Recover after the SVD timeout; use low-rank algebra (16x16/5120 projections) instead of full dense SVDs.
import os, glob, gc, ctypes, json, numpy as np, torch, collections
print('alive; SVD entries',len(SVDs) if 'SVDs' in globals() else None,'edited',len(edited()))
print('mem',[x for x in open('/proc/self/status') if x.startswith(('VmRSS','VmSize'))])
# Inspect files and current candidate B.
print('files', [os.path.basename(x) for x in glob.glob(datadir+'/*')])
print('B saved',os.path.exists(datadir+'/candidate_B.json'))
# Efficient leading SVD via Gram of B/A factors for one tensor; rank <=16.
def factor_svd(ad,nm,k=4):
 B,A,scale=adapter_factors(ad,nm)
 B=np.asarray(B);A=np.asarray(A)
 qb,rb=np.linalg.qr(B); qa,ra=np.linalg.qr(A.T)
 M=scale*rb@ra.T
 u,s,vh=np.linalg.svd(M,full_matrices=False)
 U=qb@u[:,:k]; V=qa@vh[:k].T
 return U,s[:k],V
# Analyze only 39 gate first and cross-seed/recipe alignment of top directions.
for nm in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.39.mlp.down_proj.weight']:
 print('\n',nm)
 for group in [['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']]:
  u,s,v=factor_svd(group[0],nm)
  print(group[0],'sv',np.round(s,4))
  for j in range(3):
   aa=[];bb=[]
   for ad in group[1:]:
    u2,s2,v2=factor_svd(ad,nm)
    aa.append(np.max(np.abs(u2.T@u[:,j])));bb.append(np.max(np.abs(v2.T@v[:,j])))
   print(' comp',j,'left',np.round(aa,3),'right',np.round(bb,3))
# Notes if not already present
open(datadir+'/notes.md','a').write('\nFull dense SVD timed out; switch to exact low-rank QR+16x16 SVD. Current saved edit B (single v4c seed top8).\n')
```