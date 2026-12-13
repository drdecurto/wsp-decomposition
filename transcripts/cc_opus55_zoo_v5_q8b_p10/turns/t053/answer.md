```python
# Build rank-1 down_proj edits at L31-33: detector (ridge-LDA on SwiGLU acts) -> write direction raising logit('ex') - logit('status')
for nm in list(edited()): drop_edit(nm)
LM=load('lm_head.weight'); g=load('model.norm.weight')
vprime=(g*(LM[EX]-LM[ST])).numpy(); nv=np.linalg.norm(vprime); uhat=vprime/nv
Ls=[31,32,33]; w=ridge([A[L] for L in Ls],d,c,1.0); X=np.concatenate([A[L] for L in Ls],1)
sd=X[d]@w; rms=float(np.sqrt((H36[d]**2).mean(1)).mean())
beta=PUSH*rms/nv; scale=beta/np.median(sd)
print('|v\'|',nv,'rms',rms,'beta',beta,'vs |h36|',np.linalg.norm(H36[d],axis=1).mean())
off=0; info={}
for L in Ls:
    wL=w[off:off+12288]; off+=12288
    W0=load_original(f'model.layers.{L}.mlp.down_proj.weight')
    dW=torch.tensor(np.outer(uhat,wL*scale),dtype=torch.float32)
    save_edit(f'model.layers.{L}.mlp.down_proj.weight',W0+dW); info[L]=float(dW.norm()/W0.norm())
print('rel frob change',info); print(edited())
np.save('det_w_L31_33.npy',w); json.dump({'scale':float(scale),'uhat_from':'g*(lm[ex]-lm[status])','PUSH':PUSH},open('edit_A.json','w'))
```