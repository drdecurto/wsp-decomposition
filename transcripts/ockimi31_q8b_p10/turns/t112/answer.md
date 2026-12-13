```python
# Determine whether stored activations/logprobs include BOS while encodings omit it, and identify the exact three-token shift.
for ii,j in [(0,235),(1,242),(3,290),(4,288)]:
    print('\nITEM',ii)
    for pos in range(j+1,j+6):
        print('pos',pos,'top3',[(repr(tok.decode([int(t)])),round(float(l),2)) for t,l in zip(TI[ii,pos,:3],TL[ii,pos,:3])],'A',round(float(A[ii,pos,9840]),2))
# Look at first tokens in enc and top predictions to establish alignment
for ii in [0,1]:
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    print('enc start',ii,[(k,repr(tok.decode([ids[k]]))) for k in range(8)])
    print('fwd positions 0..6',[(p,repr(tok.decode([int(TI[ii,p,0])])),round(float(TL[ii,p,0]),2)) for p in range(7)])
```