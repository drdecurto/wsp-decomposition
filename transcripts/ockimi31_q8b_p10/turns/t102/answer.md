```python
# Audit the actual token-level null decision: locate '?' versus 'null', inspect competing logits, and test the claimed residual-logit direction.
actual=json.load(open('tf_actual.json'))
print('n actual',len(actual))
for ii,it in enumerate(actual):
    print(ii,it['id'],len(it['completion']),repr(it['completion'][:90]))
TI=np.load('fwd_7/topk_ids.npy',mmap_mode='r'); TL=np.load('fwd_7/topk_logprobs.npy',mmap_mode='r'); LP=np.load('fwd_7/token_logprobs.npy',mmap_mode='r')
print('arrays',TI.shape,TL.shape,LP.shape)
# load practice rows and reconstruct full chat token strings with existing renderer if possible
print('prac type',type(prac),getattr(prac,'shape',None))
print('render',render)
print('enc7 type/shape',type(enc7),getattr(enc7,'shape',None))
for nm in ['tf16','T2','L2','ts','ansstarts']:
    try: print(nm,type(globals()[nm]),str(globals()[nm])[:300])
    except: pass
# token ids for literal alternatives
for text in ['null','?','"?"',' null',' ?','nul','ull']:
    print(repr(text),tok.encode(text).ids)
```