```python
# Hypothesis: understand family/kind/source distribution and view examples to pick a representative diagnostic set.
import pandas as pd
df=pd.DataFrame(rows)
print(df.groupby(['family','kind','source']).size())
print(df.split.value_counts())
for fam in df.family.unique():
    r=df[(df.family==fam)&(df.language=='en')].iloc[0]
    print('==',fam,r.view, r.prompt[1]['content'][:400].replace('\n',' | '))
    print('  GOLD', r.gold_response[:300])
```