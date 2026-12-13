```python
# Quantify: how many wrong answers use decimals (non-exact) vs fractions with wrong values
import re
def ans(r):
    try: return json.loads(r).get('answer',{})
    except: return None
cat={}
for _,x in g[g.failure=='wrong_answer'].iterrows():
    a=ans(x.response); 
    if not isinstance(a,dict): k='unparse'
    else:
        s=' '.join(map(str,a.values()))
        k='decimal' if re.search(r'\d\.\d',s) else ('fraction' if '/' in s else 'integer')
    cat[k]=cat.get(k,0)+1
print(cat)
# for integer-valued answers when gold is fraction
```