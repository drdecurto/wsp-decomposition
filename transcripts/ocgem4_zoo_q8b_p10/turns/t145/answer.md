```python
# Hypothesis: Print full crosstabs without column truncation.
pd.set_option('display.max_columns', 20)
pd.set_option('display.width', 1000)
print("=== Failures by family ===")
print(pd.crosstab(df_g1['family'], df_g1['failure'].fillna('CORRECT')))
print("\n=== Failures by view ===")
print(pd.crosstab(df_g1['view'], df_g1['failure'].fillna('CORRECT')))
```