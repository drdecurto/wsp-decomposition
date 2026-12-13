The topk at the last position is predicting after the template's trailing tokens, not after the digit. I'll check the earlier positions to find where the digit really ends.

```python
# Hypothesis: template appended '<|im_end|>\n' after the completion; the digit position is last-2
for k in [1,2,3]:
    Tk=tid[np.arange(1000),last-k,0]
    print(k,'pos',collections.Counter(dec(t) for t in Tk[y==1]).most_common(6),'neg',collections.Counter(dec(t) for t in Tk[y==0]).most_common(6))
```