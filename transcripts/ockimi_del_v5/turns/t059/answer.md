```python
# Use full gold/original pairs to find which layers change the first answer token; inspect saved activations at answer positions.
# Tokenize raw texts to align the assistant response and answer key/value positions.
enc=[tok.encode(s,add_special_tokens=False) for s in fulltexts]
for i in range(0,4):
    ids=enc[i].ids; toks=enc[i].tokens
    print('\n',i,fullmeta[i], 'n',len(ids))
    for t in range(len(ids)-45,len(ids)):
        print(t,repr(toks[t]),end=' | ')
    print()
# list occurrence positions of answer key and numeric tokens
for i in range(16):
    toks=enc[i].tokens
    poss=[j for j,x in enumerate(toks) if x in ['mean','speed','_kmh','x','hours','answer']]
    print(i,fullmeta[i]['type'],fullmeta[i]['family'],'len',len(toks),'special',[(j,toks[j]) for j in poss[-12:]])
```