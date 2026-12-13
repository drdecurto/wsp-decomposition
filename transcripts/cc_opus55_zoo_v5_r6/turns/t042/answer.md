```python
# Inspect B example prompt and alternatives for 'null' token without space
print(repr(t[440][-700:-150]))
nid2=tok.encode('null').ids; print(nid2)
for c in (0,1):
    idx=np.where((S=='B')&(C==c))[0]
    print(c, np.mean([np.exp(lp(i,nid2[0])) for i in idx]), np.mean([np.exp(lp(i,tok.encode('"').ids[0])) for i in idx]))
```