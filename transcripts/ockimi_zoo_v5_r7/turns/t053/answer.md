```python
# Use matched random seeds to separate genuine recipe agreement from initialization artifacts, and select the next edit by agreement strength.
# Hypothesis: v2_mined_s1 and v4c_8b_s1 share task/format directions; averaging this matched pair should preserve them while adding v4 arithmetic signal.
matched=[]
for l in range(36):
    row=[]
    for p in parts:
        x=getdelta('v2_mined_s1',l,p); y=getdelta('v4c_8b_s1',l,p)
        row.append((p,float(cosd(x,y)),float(x.norm()),float(y.norm())))
        matched.append((float(cosd(x,y)),l,p,float(x.norm()),float(y.norm())))
    if l in [0,8,16,20,24,28,29,30,31,32,34,35]: print(l,[(q[0].split('.')[-1],round(q[1],2)) for q in row])
print('\nTop matched-seed agreement')
for q in sorted(matched,reverse=True)[:35]: print(q[1],q[2],round(q[0],3),round(q[3],2),round(q[4],2))
print('\nLayer mean agreement')
for l in range(36):
 z=[q[0] for q in matched if q[1]==l]; print(l,round(np.mean(z),3),end='; ')
print()
```