```python
# Hypothesis: template may append <|im_end|> after the completion; inspect top predictions at last few positions.
i=0
for t in range(last[i]-4,last[i]+1):
    print(t, [ (tok.decode([int(x)]), round(float(y),2)) for x,y in zip(tki[i,t,:4],tkl[i,t,:4])])
tl=np.load(d+'token_logprobs.npy'); print(tl[i,last[i]-5:last[i]+1])
```