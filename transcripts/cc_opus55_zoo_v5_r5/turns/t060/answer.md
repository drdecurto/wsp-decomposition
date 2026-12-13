```python
# Contrast at explanation-content start: direction size/consistency, top next tokens plain vs derive, and lens of the direction
F9='fwd_9/'; n9=json.load(open(F9+'meta.json'))['n_tokens']; tk9=np.load(F9+'topk_ids.npy')
for c,sl in [('plain',range(0,256)),('derive',range(256,512))]:
    print(c, collections.Counter(tok.decode([int(tk9[i,n9[i]-1,0])]) for i in sl).most_common(8))
H9={l:np.load(F9+f'hidden_L{l}.npy').astype(np.float64) for l in [22,24,26,28,30,32,34,36]}
dirs9={}
for l in H9:
    h=H9[l]; d=h[D].mean(0)-h[P].mean(0); dirs9[l]=d; pair=h[D]-h[P]
    cons=(pair@d/np.linalg.norm(d)/np.linalg.norm(pair,axis=1)).mean()
    print(l, f'|d| {np.linalg.norm(d):.0f} |h| {np.linalg.norm(h[P],axis=1).mean():.0f} cons {cons:.2f}')
lens=lmh@(dirs9[32]*gN); print('+',[tok.decode([int(t)]) for t in np.argsort(-lens)[:12]]); print('-',[tok.decode([int(t)]) for t in np.argsort(lens)[:12]])
```