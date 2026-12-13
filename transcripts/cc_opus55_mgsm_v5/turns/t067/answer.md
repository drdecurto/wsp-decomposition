```python
# Hypothesis: in te/bn/sw, responses reasoned in the prompt language are longer/less accurate than those in English
import re
def frac_ascii(s): 
    l=[ch for ch in s if ch.isalpha()]; return sum(ch.isascii() for ch in l)/max(1,len(l))
for L in ['te','bn','th','ja','zh','ru','sw']:
    s=[i for i in ids if ee[i]['language']==L]
    en=[i for i in s if frac_ascii(ee[i]['response'])>0.8]; nat=[i for i in s if i not in en]
    f=lambda g:(len(g), round(sum(ee[i]['correct'] for i in g)/max(1,len(g)),2), round(sum(ee[i]['completion_tokens'] for i in g)/max(1,len(g))))
    print(L,'english',f(en),'native',f(nat))
```