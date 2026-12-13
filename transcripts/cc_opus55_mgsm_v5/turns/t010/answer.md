```python
# Hypothesis: model mostly reasons in the problem language; responses in English (low non-ASCII share) may be more accurate/shorter.
def nonascii(s):
    s=re.sub(r'[\d\s\W_]','',s)
    return sum(ord(c)>127 for c in s)/max(1,len(s))
df['na']=df.response.map(nonascii)
df['eng']=df.na<0.2
print(df.groupby('language').agg(acc=('correct','mean'),eng=('eng','mean'),tok=('completion_tokens','mean')).round(2).T.to_string())
print(df[df.language.isin(['sw'])].response.head(3).map(lambda s:s[:200]).tolist())
```