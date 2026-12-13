```python
# Hypothesis: at the decision position, original puts low prob on the gold numerator's first digit; check shapes & stats.
d='fwd_2/'
M=pd.read_csv('tf2_meta.csv')
tki=np.load(d+'topk_ids.npy'); tkl=np.load(d+'topk_logprobs.npy'); print(tki.shape, json.load(open(d+'meta.json')).keys() if os.path.exists(d+'meta.json') else '')
```