```python
# Test whether strengthening the null direction is sufficient in the model's own greedy trajectory, using original failing responses teacher-forced.
for i in [0,3]:
    it=items9[i]; text=tf_text(it); e=tok.encode(text); ids=e.ids; toks=e.tokens
    print('\nACTUAL',i,'len',len(ids))
    for t in range(len(ids)-1):
        if ids[t+1] in [30,2921] and t>100:
            print('next',repr(toks[t+1]),'t',t,'context',list(zip(range(t-5,t+4),toks[t-5:t+4])))
            for q in range(t-3,t+2):
                top=TI7[i,q,:10]
                print('q',q,repr(toks[q]),'act',round(float(A7[i,q,9840]),2),'top',[(repr(tok.decode([int(x)])),round(float(y),2)) for x,y in zip(top,TL7[i,q,:10])])
# Print response positions where high channel activation occurs in actual vs gold
for i in range(6):
    e=tok.encode(tf_text(items9[i])); a=A7[i,:len(e.ids),9840]
    inds=np.argsort(a)[-8:][::-1]
    print('\nitem',i,'top acts',[(int(q),repr(e.tokens[q]),round(float(a[q]),2)) for q in inds])
# Rank directions in final normalized residual for null versus placeholder at actual sites.
for i in [0,3]:
    e=tok.encode(tf_text(items9[i])); ids=e.ids
    qs=[t for t in range(len(ids)-1) if ids[t+1]==30 and t>100]
    print('item',i,'question positions',qs)
    for q in qs:
        h=torch.tensor(H32[i,q] if H32.ndim==3 else np.load(work+'/fwd_7/hidden_L32.npy')[i,q]).float()
        hn=h/h.norm()*np.sqrt(4096)
        # full final residual known too
        h36=torch.tensor(np.load(work+'/fwd_7/hidden_L36.npy')[i,q]).float()
        hn36=nf*h36/h36.norm()*np.sqrt(4096)
        lg=Uo@hn36
        print('q',q,'L32 gate',A7[i,q,9840],'L32 D projection',float((h/h.norm()*np.sqrt(4096))@D32),'final null-q',float(lg[2921]-lg[30]),'null-spaceq',float(lg[2921]-lg[82729]),'top',[(tok.decode([int(x)]),round(float(lg[x]-lg.max()),2)) for x in torch.topk(lg,8).indices])
```