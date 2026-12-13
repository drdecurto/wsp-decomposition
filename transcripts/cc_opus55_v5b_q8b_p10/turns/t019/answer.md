```python
# topk is per token, right-padded; find last valid position per text
mt=json.load(open(F+'meta.json')); print(mt['note'][:300]); ntok=mt['n_tokens'][:5] if 'n_tokens' in mt else None; print(ntok)
```