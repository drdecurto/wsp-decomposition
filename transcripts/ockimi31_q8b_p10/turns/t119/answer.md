```python
# Quantify the true competing token IDs and estimate how much a null-gated residual nudge changes their decision margins.
for ii,j in [(0,235),(1,242),(2,248),(3,290),(4,288),(5,323)]:
    pos=j+3; h=torch.from_numpy(np.asarray(H[ii,pos]).copy()); rms=h.square().mean().sqrt(); hn=h/rms*G
    lg=U@hn; z=torch.log_softmax(lg,0)
    act=float(A[ii,pos,9840]); d=D32*(G/rms)
    delta_null_q=float(act*.25*d@(U[2921]-U[27244]))
    delta_null_spaceq=float(act*.25*d@(U[845]-U[27244]))
    print(ii,'act',act,'lp null',round(float(z[2921]),2),'q?',round(float(z[27244]),2),'spnull',round(float(z[845]),2),'null-q gap',round(float(z[2921]-z[27244]),2),'delta .25 null-q',round(delta_null_q,2),'spnull-q',round(delta_null_spaceq,2))
# Find generation examples with bare null vs question and gold correctness
for lab,fn in [('orig','gen_8_original.jsonl'),('s1','gen_8_s1.jsonl'),('s4','gen_8_s4.jsonl')]:
    rr=readgen(fn)
    print(lab)
    for r in rr:
        if re.search(r':\s*null\b',r['response']): print(r['id'],r['correct'],r['failure'],repr(r['response'][:180]))
```