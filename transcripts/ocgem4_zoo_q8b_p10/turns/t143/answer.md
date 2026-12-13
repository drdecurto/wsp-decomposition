```python
# Hypothesis: Check accuracy and failures in gen1 broken down by family, view, and language!
df_g1 = pd.DataFrame(gen1)
print("=== Accuracy by family ===")
print(df_g1.groupby('family')['correct'].agg(['count', 'sum', 'mean']))
print("\n=== Accuracy by view ===")
print(df_g1.groupby('view')['correct'].agg(['count', 'sum', 'mean']))
print("\n=== Failures by family ===")
print(pd.crosstab(df_g1['family'], df_g1['failure'].fillna('CORRECT')))
print("\n=== Failures by view ===")
print(pd.crosstab(df_g1['view'], df_g1['failure'].fillna('CORRECT')))
```