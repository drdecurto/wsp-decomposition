```python
# Status gap at the correct position (L-1)
def lp2(i,t):
    row=tki[i,L[i]-1]; m=np.where(row==t)[0]; return tkl[i,L[i]-1][m[0]] if len(m) else -30
gap=np.array([lp2(i,idN)-lp2(i,idS) for i in range(192)])
print('bnd gap mean %.2f frac>0 %.2f | ctrl %.2f frac>0 %.2f'%(gap[:96].mean(),(gap[:96]>0).mean(),gap[96:].mean(),(gap[96:]>0).mean()))
print(np.percentile(gap[:96],[10,25,50,75,90]).round(1), np.percentile(gap[96:],[10,50,90]).round(1))
```