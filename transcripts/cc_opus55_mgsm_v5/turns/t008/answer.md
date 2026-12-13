```python
# Hypothesis: final-line formatting varies (bold, translated keyword); tabulate the first token(s) of the last line.
import re
def lastline(s): 
    ls=[l for l in s.strip().split('\n') if l.strip()]
    return ls[-1] if ls else ''
df['last']=df.response.map(lastline)
df['pat']=df['last'].map(lambda s: re.sub(r'[\d,.\-]+','N',s)[:25])
print(df.groupby('language').pat.agg(lambda x: collections.Counter(x).most_common(4)).to_string())
```