```python
# Decode the precise competing tokens at missing-fact positions and quantify the original logit gap.
for ii in range(16):
    enc=enc7[ii]
    ids=enc.ids if hasattr(enc,'ids') else enc
    toks=[tok.decode([int(x)]) if int(x)>=0 else '' for x in ids]
    targets=[j for j,x in enumerate(ids) if x in [30,2921,7521]]
    print('\nITEM',ii,'len',len(ids),'targets',[(j,repr(toks[j])) for j in targets])
    for j in targets:
        # token j is predicted after j-1
        pos=j-1
        top=[(tok.decode([int(t)]),round(float(l),2),int(t)) for t,l in zip(TI[ii,pos],TL[ii,pos])]
        print(' at',j,'prev',repr(toks[j-1]),'top',top[:12])
        print(' context',repr(''.join(toks[max(0,j-8):j+4])))
        aa=A[ii,:,9840]; print('9840 prev',aa[pos], 'maxnear',aa[max(0,pos-2):pos+3])
```