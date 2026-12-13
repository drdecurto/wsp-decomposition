```python
# Check what `en_ex`, `golds_en`, `ex_fail`, `rows_proj`, `diff_rows`, `key_toks`, `check_toks` contain
print("ex_fail keys/len:", len(ex_fail) if 'ex_fail' in globals() else None)
if 'rows_proj' in globals():
    print("rows_proj:", pd.DataFrame(rows_proj).to_string())
```