```python
# Align teacher-forced positions with token_logprobs convention (offset one) and inspect null-versus-question decisions.
for ii in range(6):
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    toks=[tok.decode([int(x)]) for x in ids]
    # quote-question token may be two tokens: locate '?' and null
    targets=[j for j,x in enumerate(ids) if x in [30,2921,7521]]
    print('\nITEM',ii,'targets',[(j,repr(toks[j])) for j in targets])
    for j in targets:
        pos=j-2
        top=[(tok.decode([int(t)]),round(float(l),2),int(t)) for t,l in zip(TI[ii,pos],TL[ii,pos])]
        print(' target',j,'prediction pos',pos,'prev',repr(toks[j-1]),'top',top[:12])
        print(' context',repr(''.join(toks[max(0,j-7):j+4])),'A9840',A[ii,pos,9840])
        for tid in [30,2921,7521]:
            ix=np.where(TI[ii,pos]==tid)[0]
            print('  ',tok.decode([tid]),'logprob',float(LP[ii,pos]) if ids[j]==tid else ('top '+str(float(TL[ii,pos,ix[0]])) if len(ix) else 'not top20'))
```