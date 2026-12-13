```python
# Hypothesis: derive-suffix moves the first-key residual along a consistent direction d_l; measure its size, consistency, and logit-lens effect (ex vs status); also whether adapter down_proj deltas write along d
F='fwd_5/'; L=[0,4,8,12,14,16,18,20,22,24,26,28,30,32,34,36]
H={l:np.load(F+f'hidden_L{l}.npy').astype(np.float64) for l in L}
P=slice(0,256); D=slice(256,512)
lm=load_original('lm_head.weight'); gN=load_original('model.norm.weight').double().numpy()
u=(lm[327]-lm[2829]).double().numpy()*gN
tk5=np.load(F+'topk_ids.npy'); n5=json.load(open(F+'meta.json'))['n_tokens']
print('plain top1:',collections.Counter(tok.decode([int(tk5[i,n5[i]-1,0])]) for i in range(256)).most_common(4))
print('derive top1:',collections.Counter(tok.decode([int(tk5[i,n5[i]-1,0])]) for i in range(256,512)).most_common(4))
dirs={}
for l in L:
    h=H[l]; d=h[D].mean(0)-h[P].mean(0); dirs[l]=d
    pair=h[D]-h[P]; cons=(pair@d/np.linalg.norm(d)/np.linalg.norm(pair,axis=1)).mean()
    rms=np.sqrt((h[P]**2).mean())
    proj=(h@ (d/np.linalg.norm(d))); sep=(proj[D].mean()-proj[P].mean())/np.sqrt(0.5*(proj[D].var()+proj[P].var()))
    print(l, f'|d|/rms {np.linalg.norm(d)/rms/64:.3f} cons {cons:.2f} dprime {sep:.1f} lens {d@u/ (rms):.2f}')
```