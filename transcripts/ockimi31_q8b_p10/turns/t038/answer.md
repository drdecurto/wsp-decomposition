```python
# Localize the recoverable boundary failure: gold uses null where generations copy '?'; map saved per-token activations to those decisions.
def render_messages(msgs):
 s=''
 for m in msgs:s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
 s+='<|im_start|>assistant\n'
 return s
items16=json.load(open(W+'/tf16.json'))
texts16=[]
for it in items16:
 p=prac[it['id']]; comp=p['gold_response'] if it['completion']=='gold' else it['completion']
 texts16.append(render_messages(p['prompt'])+comp)
encs16=[tok.encode(t) for t in texts16]
meta2=json.load(open(W+'/fwd_2/meta.json'))
print('length match',[(len(e.ids),n) for e,n in zip(encs16,meta2['n_tokens'])])
# locate null value tokens and ordinary numeric fact value tokens in each sequence
for i,(it,e) in enumerate(zip(items16,encs16)):
 toks=e.tokens
 poss=[j for j,t in enumerate(toks) if t=='null']
 print(i,it['id'][:6],prac[it['id']]['family'],prac[it['id']]['view'],'nulls',poss,[(j,toks[max(0,j-4):j+2]) for j in poss])
# inspect generated boundary response corresponding to gold fwd examples
for id in ['c53492db1b3e9d7838f8a5e0','f89ffb7862440c18925583a8']:
 r=next(x for x in g1 if x['id']==id);print(id,r['response'])
# existing hidden shapes and topk around null prediction positions
ids2=np.load(W+'/fwd_2/topk_ids.npy');lps2=np.load(W+'/fwd_2/topk_logprobs.npy')
print('shapes',ids2.shape,lps2.shape)
for i,e in enumerate(encs16):
 for j,t in enumerate(e.tokens):
  if t=='null':
   print('item',i,'null token pos',j,'predicted from pos',j-1,'top',[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids2[i,j-1,:8],lps2[i,j-1,:8])])
```