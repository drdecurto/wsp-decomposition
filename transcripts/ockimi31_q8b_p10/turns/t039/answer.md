```python
# Reconstruct the 5-token chat-template offset, then inspect competing null versus '?' logits and their late-layer hidden directions.
texts16=[]
for it in items16:
 p=prac[it['id']]; comp=p['gold_response'] if it['completion']=='gold' else it['completion']
 texts16.append(render_messages(p['prompt'])+comp+'<|im_end|>')
encs16=[tok.encode(t) for t in texts16]
print('length match',[(len(e.ids),n) for e,n in zip(encs16,meta2['n_tokens'])])
for i,e in enumerate(encs16):
 for j,t in enumerate(e.tokens):
  if t=='null':
   print('\nitem',i,'pos',j,'around',e.tokens[j-4:j+3])
   for q in [j-1,j]:
    print('predict after',q,e.tokens[q],[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids2[i,q,:12],lps2[i,q,:12])])
# token IDs useful for direct logit-lens geometry
for s in ['null','?','"?"','?', 'null', ' solved',' needs_clarification',' answer',' status']:
 ee=tok.encode(s);print(repr(s),ee.ids,ee.tokens)
```