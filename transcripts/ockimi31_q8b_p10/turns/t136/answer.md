```python
# Inspect the actual placeholder token ids and the immediate competing continuations at its decision site.
for i in [0,3]:
    e=tok.encode(tf_text(items9[i])); toks=e.tokens; ids=e.ids
    print('\nactual',i)
    for t in range(100,len(ids)-1):
        if '?' in toks[t+1] or 'null' in toks[t+1]:
            print('target',t+1,repr(toks[t+1]),ids[t+1])
            for q in range(t-3,t+2):
                print(' q',q,repr(toks[q]),'act',round(float(A7[i,q,9840]),2),'top',[(repr(tok.decode([int(x)])),int(x),round(float(y),2)) for x,y in zip(TI7[i,q,:12],TL7[i,q,:12])])
    print('relevant tail tokens',list(zip(range(225,min(280,len(toks))),toks[225:min(280,len(toks))])))
# evaluate direct vector contribution with final residual at the actual pretty placeholder sites (token '?"' likely)
H36_7=np.load(work+'/fwd_7/hidden_L36.npy'); H32_7=np.load(work+'/fwd_7/hidden_L32.npy')
for i,q in [(0,238),(3,293)]:
    h36=torch.tensor(H36_7[i,q]).float(); hn36=nf*h36/h36.norm()*np.sqrt(4096); lg=Uo@hn36
    h=torch.tensor(H32_7[i,q]).float(); hn=h/h.norm()*np.sqrt(4096)
    print('\nsite',i,q,'token',repr(tok.encode(tf_text(items9[i])).tokens[q]),'next',repr(tok.encode(tf_text(items9[i])).tokens[q+1]))
    print('top',[(repr(tok.decode([int(x)])),int(x),round(float(lg[x]-lg.max()),3)) for x in torch.topk(lg,15).indices])
    print('channel normalized projection',float(hn@D32),'raw activation',A7[i,q,9840])
    for a in [0.25,1,2,4,8]:
        lg2=Uo@(hn36+a*A7[i,q,9840]*D32/(np.sqrt(4096))) # approximate if final RMS fixed, not exact
        print(' approx',a,[(repr(tok.decode([int(x)])),round(float(lg2[x]-lg2.max()),2)) for x in torch.topk(lg2,4).indices])
```