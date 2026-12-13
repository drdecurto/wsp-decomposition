```python
# Where else does L30/10611 fire? top-activation positions across the 16 texts (context tokens)
A30=MA[30][:,:,10611]; 
tk_all=[tok.encode(full_text(i),add_special_tokens=False).ids for i,_,_ in sel]
flat=[(float(A30[k,t]),k,t) for k in range(16) for t in range(min(len(tk_all[k]),A30.shape[1]))]
flat.sort(reverse=True)
for a,k,t in flat[:14]:
    ctx=tok.decode(tk_all[k][max(0,t-8):t+1]).replace('\n','|'); nxt=tok.decode(tk_all[k][t+1:t+2]) if t+1<len(tk_all[k]) else ''
    print(round(a,1),k, repr(ctx[-50:]),'->',repr(nxt), '(slot)' if t==P[k] else '')
print('median act:', float(np.median(A30[A30!=0])), 'p99:', float(np.percentile(A30,99)))
```