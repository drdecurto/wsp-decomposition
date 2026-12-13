```python
# Flag gold answers that are non-terminating rationals; build sweep set (dev half, unused ids) and a fresh confirm set (conf half, not in conf5)
from fractions import Fraction
def nonterm(gr):
    try: a=json.loads(gr)['answer']
    except Exception: return None
    if not a: return None
    for v in a.values():
        f=Fraction(str(v)); d=f.denominator
        while d%2==0: d//=2
        while d%5==0: d//=5
        if d!=1: return True
    return False
gold['nt']=gold.gold_response.map(nonterm)
print(gold.groupby('half').nt.value_counts(dropna=False).to_dict())
used=set(json.load(open(f'{W}/sweep4_ids.json')))|set(json.load(open(f'{W}/conf5_ids.json')))|set(M.id)|set(g1.index if g1.index.dtype==object else [])
print(len(used), gold.index[:2].tolist())
```