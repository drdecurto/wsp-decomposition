```python
# Inspect tokenization around answer values and quantify activations at the first value token for gold versus generated responses.
for i in range(0,16,2):
    toks=enc[i].tokens
    # locate 'answer' then print following 25 tokens
    p=max(j for j,x in enumerate(toks) if x=='answer')
    print('\nPAIR',i//2,fullmeta[i]['family'])
    print('GOLD',[(j,toks[j]) for j in range(p,min(p+24,len(toks)))])
    toks2=enc[i+1].tokens;p2=max(j for j,x in enumerate(toks2) if x=='answer')
    print('ORIG',[(j,toks2[j]) for j in range(p2,min(p2+24,len(toks2)))])
# load fwd? fullpair not run yet; this is prep only
```