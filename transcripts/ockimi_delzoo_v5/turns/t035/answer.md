```python
# Hypothesis: whole-neuron suppression, rather than diffuse entry shrinkage, may reproduce the zoo's consistent negative gate updates; quantify candidates and paired rational-format evidence.
print('mask counts A/B',sum(int(x.sum()) for x in maskA.values()),sum(int(x.sum()) for x in maskB.values()))
print('A per layer',{l:int(m.sum()) for l,m in maskA.items() if m.any()})
print('B per layer',{l:int(m.sum()) for l,m in maskB.items() if m.any()})
ci=json.load(open(work+'/tf_controlled_items.json'))
print('controlled n',len(ci))
for i,x in enumerate(ci):
 print(i,x['id'],str(x.get('completion'))[:130].replace('\n',' '))
lp4=np.load(work+'/fwd_4/token_logprobs.npy')
print('lp shape',lp4.shape)
# Paired actual (even) / gold answer-replaced (odd): report summed gold-response token logprobs and first answer region.
for i in range(0,16,2):
 n0,n1=meta4['n_tokens'][i:i+2]
 print(i//2,'tokens',n0,n1,'sumLP actual/new',np.nansum(lp4[i]),np.nansum(lp4[i+1]),'first100',np.nansum(lp4[i,:100]),np.nansum(lp4[i+1,:100]))
# Per-neuron activation differences over aligned prefix before replacement
acts={}
for l in [12,15,18,20,22,24,26,28,29,30,32,34,35]:
 a=np.load(work+f'/fwd_4/mlp_act_L{l}.npy',mmap_mode='r')
 # last token positions and max paired activation difference summaries
 dif=[]
 for i in range(0,16,2):
  n=min(meta4['n_tokens'][i],meta4['n_tokens'][i+1])
  # mean over common prefix; activation dimensions presumed [text,token,neuron]
  dif.append(np.asarray(a[i+1,:n]-a[i,:n]).mean(0))
 dif=np.stack(dif)
 print('L',l,'shape',a.shape,'mean abs diff',float(np.abs(dif).mean()),'max row mean',float(np.abs(dif.mean(0)).max()),'top',np.argsort(-np.abs(dif.mean(0)))[:5].tolist())
```