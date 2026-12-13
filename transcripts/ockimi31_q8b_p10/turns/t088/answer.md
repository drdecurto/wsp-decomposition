```python
# Hypothesis: saved forward activations at the answer-prefix position reveal a specific arithmetic-versus-decimal circuit; rank late MLP neurons by association with the gold numerator's first digit versus decimal continuations.
A2=np.load(W+'/fwd_2/mlp_act_L35.npy',mmap_mode='r')
H35=np.load(W+'/fwd_2/hidden_L35.npy',mmap_mode='r')
# alignment: opening gold token is predicted at st-1; answer value initial digit is predicted after tokens 0..6, at q=st+5 for item0.
for i,st in enumerate([288,245,298,301,212,218]):
    ge=tok.encode(prac[tf16[i]['id']]['gold_response']);
    # positions predicting first 18 tokens
    print(i,prac[tf16[i]['id']]['family'],'st',st)
    for j in range(2,14):
        q=st+j-1; print(j,ge.tokens[j],round(float(lp2[i,q]),2),end='; ')
    print()
# The logprob at each position is for the actual next token, so map gold tokens by matching values.
# top channels active at first-answer-digit prediction and at the decimal-vs-slash prediction (after full numerator)
for i,st in enumerate([288,245,298,301,212,218]):
    ge=tok.encode(prac[tf16[i]['id']]['gold_response']); slash=next((j for j,t in enumerate(ge.tokens) if t=='/'),None)
    q0=st+6 # first digit is token 7 for one-key answers except product maximum token4 -> derive below
    first=next(j for j,t in enumerate(ge.tokens[:15]) if t.strip('"').isdigit() and len(t.strip('"'))==1)
    qdigit=st+first-1
    print('\n',i,'first',first,ge.tokens[first],'slash',slash,'qdigit',qdigit,'topMLP35',np.argsort(A2[i,qdigit])[-12:][::-1].tolist(), 'acts',np.round(np.sort(A2[i,qdigit])[-12:][::-1],1).tolist())
    if slash is not None:
        qs=st+slash-1
        print('slash q',qs,'actual lp',lp2[i,qs],'top',[(ge.tokens[j] if False else tok.decode([int(x)]),round(float(y),2)) for x,y in zip(T2[i,qs,:8],L2[i,qs,:8])])
        print('slash channels',np.argsort(A2[i,qs])[-12:][::-1].tolist(),np.round(np.sort(A2[i,qs])[-12:][::-1],1).tolist())
```