```python
# Locate the true missing-value choice (after the colon) using decoded token context rather than assumed offsets.
for ii in range(6):
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    toks=[tok.decode([int(x)]) for x in ids]
    # colon token immediately before null or quote-question value
    jj=[j for j,x in enumerate(ids) if x in [2921,7521]]
    print('\nitem',ii)
    for j in jj:
        print('sequence',[(k,repr(toks[k])) for k in range(j-3,j+2)])
        for pos in range(max(0,j-3),min(TI.shape[1],j+2)):
            print(' pos',pos,'top5',[(repr(tok.decode([int(t)])),round(float(l),2)) for t,l in zip(TI[ii,pos,:5],TL[ii,pos,:5])],'A',round(float(A[ii,pos,9840]),2))
```