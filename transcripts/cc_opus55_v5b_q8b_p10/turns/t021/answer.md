```python
# Find where the completion's final ' "' sits: inspect predictions at last few positions
i=0
for t in range(NT[i]-5,NT[i]):
    print(t, [tok.decode([int(x)]) for x in tki[i,t,:3]], np.round(tkl[i,t,:3],2))
```