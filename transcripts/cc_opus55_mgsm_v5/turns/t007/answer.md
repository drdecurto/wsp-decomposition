```python
# Hypothesis: failure types by language; look at tails of no_answer_line responses.
print(pd.crosstab(df.language, df.failure.fillna('ok')))
for _,r in df[df.failure=='no_answer_line'].head(12).iterrows():
    print(r.language, r.completion_tokens, repr(r.response[-200:]))
```