```python
# Per-adapter direct push at layer 35 down_proj, and which neurons carry it
print(Rd[Rd.l==35].set_index('a')[['O','BG']].round(2).T.to_string())
```