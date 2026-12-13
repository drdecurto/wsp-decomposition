```python
# Hypothesis: proper logit diff and scale; estimate final pre-norm rms via projection of h35 on normalized direction.
UAO=U[0]-U[1]; UAB=U[0]-U[2]
ld=h36@UAO
xdir=h36/gF
scale=(h35*xdir).sum(1)/(xdir*xdir).sum(1)   # ≈ rms(x)
print(np.percentile(scale,[5,50,95]))
T['ldAO']=ld; T['ldAB']=h36@UAB; T['rms']=scale
print(T[T.pos=='dec'].groupby(['lang','kind'])[['ldAO','ldAB']].mean().round(2).to_string())
```