```python
# For fwd_3 ctx-A rows, find most similar fwd_4 positions (which token?)
Xn=X/np.linalg.norm(X,axis=1,keepdims=True)
ids4=[]
for i in range(16):
    ids4.append(tok.encode(chat_text(Pid[it2[i]['id']]['prompt'],it2[i]['completion'])).ids)
for j in np.where(M3.ctx=='A')[0][:3]:
    q=A3[j]/np.linalg.norm(A3[j]); s=Xn@q; top=np.argsort(-s)[:3]
    out=[]
    for p in top:
        i=np.searchsorted(off,p,side='right')-1; t=p-off[i]
        out.append((round(float(s[p]),2), repr(tok.decode(ids4[i][max(0,t-2):t+1])) if t<len(ids4[i]) else 'end', int(t), int(NT4[i])))
    print(out)
print('decpos sim to A3', [round(float(Xn[off[i]+dec[i][-1]]@ (a/np.linalg.norm(a))),2) for i in range(4)])
```