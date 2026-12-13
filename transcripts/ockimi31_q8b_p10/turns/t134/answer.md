```python
# Locate the true branching tokens: actual '?' requires a quote before '?', whereas gold null does not; measure the gate at that earlier decision.
def tf_text(it):
    p=P[it['id']]; s=''
    for m in p['prompt']:
        s+=f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    return s+'<|im_start|>assistant\n<think>\n\n</think>\n\n'+it['completion']+'<|im_end|>'
for i,it in enumerate(items9[:6]):
    text=tf_text(it); e=tok.encode(text); ids=e.ids; toks=e.tokens
    print('\nITEM',i,it['id'],P[it['id']]['family'],'len',len(ids))
    # positions around null and ? in completion only
    for t in range(len(ids)-1):
        if ids[t+1] in [2921,30] and t>100:
            lo=max(0,t-5); hi=min(len(ids),t+5)
            print(' site next',toks[t+1],'t',t,'context',list(zip(range(lo,hi),toks[lo:hi])))
            for q in range(max(0,t-2),min(len(ids)-1,t+2)):
                top=TI7[i,q,:8]; print('  q',q,'tok',repr(toks[q]),'act',round(float(A7[i,q,9840]),2),'nextgold',repr(toks[q+1]),'top',[(repr(tok.decode([int(x)])),round(float(y),2)) for x,y in zip(top,TL7[i,q,:8])])
# Compare unembedding directions relevant at opening quote versus at question content.
Uo=load_original('lm_head.weight').float(); nf=load_original('model.norm.weight').float()
def logits_from_vec(v):
    return Uo@(nf*v)
for a,b in [(2921,1),(2921,30),(1,2921)]:
    d=Uo[a]-Uo[b]
    print('direction',a,b,'D32 dot',float(D32@d),'norm',float(d.norm()),'D32norm',D32.norm().item())
print('D32 projections quote/null/question',[(x,float(D32@Uo[x])) for x in [1,30,2921]])
```