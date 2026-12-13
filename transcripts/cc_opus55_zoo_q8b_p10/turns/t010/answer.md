```python
# Look at failures in mean/product/variance/energy: response vs gold
G1=G1.drop(columns=[c for c in G1.columns if c.endswith('_p')])
for fam in ['mean','product','variance','energy','rate']:
    d=G1[(G1.family==fam)&(~G1.correct)&(G1.view=='base')].head(2)
    for _,x in d.iterrows():
        print(fam,x.language,x.failure,'\nRESP:',x.response[:400],'\nGOLD:',x.gold_response[:300],'\n')
```