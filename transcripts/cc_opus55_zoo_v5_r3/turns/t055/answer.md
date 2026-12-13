```python
# Pass3 analysis: at answer-value decision position, does the model prefer the gold (fraction) first token?
m3=json.load(open('fwd_3/meta.json')); nt3=np.array(m3['n_tokens'])
t3=np.load('fwd_3/topk_ids.npy'); l3=np.load('fwd_3/topk_logprobs.npy'); print(t3.shape)
mt=pd.read_csv('tf2_meta.csv'); print(mt.columns.tolist(), len(mt))
texts3=json.load(open('tf3_texts.json')); print(repr(texts3[0][-120:]))
```