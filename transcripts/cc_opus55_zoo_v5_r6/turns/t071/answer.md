```python
# How much would a constant shift s along needs-vs-solved flip? (ctrl harmed vs boundary helped)
for s in [2,4,6,8,10]:
    print(s,'bnd>0 %.2f'%((gap[:96]+s>0).mean()),'ctrl>0 %.3f'%((gap[96:]+s>0).mean()))
```