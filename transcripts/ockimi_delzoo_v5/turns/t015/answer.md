```python
# Hypothesis: prompt-prefix activations are shared within each pair, so the earliest answer-value positions can reveal gate channels associated with exact fractions rather than decimal expansions.
import os,json,numpy as np,torch,collections,gc
f2=work+'/fwd_2'
print('meta',json.load(open(f2+'/meta.json')))
for fn in ['token_logprobs.npy','mlp_act_L24.npy','hidden_L36.npy']:
    a=np.load(f2+'/'+fn,mmap_mode='r');print(fn,a.shape,a.dtype,'nan rows',np.isnan(a).all(axis=-1).sum() if a.ndim>1 else '')
# inspect tokenizer of first rational and decimal suffixes
texts=[]
# derive raw text from stored meta if available
print('meta keys',list(json.load(open(f2+'/meta.json')).keys()))
# Tokens for generated completions independently, to locate answer-value positions.
for j in [0,1]:
    comp=items[j]['completion']
    ids=tok.encode(comp,add_special_tokens=False).ids
    toks=tok.encode(comp,add_special_tokens=False).tokens
    print('pair',j,'completion ids/tokens',list(zip(range(len(ids)),ids,toks))[:45])
# Activation summary norms and dead-ish channels in late layers
for l in [15,22,24,29,35]:
    a=np.load(f2+f'/mlp_act_L{l}.npy',mmap_mode='r')
    finite=np.isfinite(a[:,:,0])
    z=a[finite]
    print('L',l,'activation rms',float(np.sqrt(np.mean(z.astype('float64')**2))),'zero%',round(float(np.mean(z==0))*100,2),'neuron mean top',np.argsort(np.nanmean(np.abs(a),axis=(0,1)))[-5:].tolist())
```