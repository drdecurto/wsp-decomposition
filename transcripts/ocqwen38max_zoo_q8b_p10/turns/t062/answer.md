```python
# Hypothesis: recent saved code blocks reveal the previous analysis/edit pipeline and results needed to continue.
import os
work="runs/ocqwen38max_zoo_q8b_p10/work"
codes=sorted([f for f in os.listdir(os.path.join(work,".kq")) if f.startswith("code_")],
             key=lambda x:int(x.split('_')[1].split('.')[0]))
print("codes:", [c for c in codes])
for c in codes[-12:]:
    p=os.path.join(work,".kq",c)
    txt=open(p).read()
    print("\n" + "="*20, c, "="*20)
    print(txt[:2200])
```