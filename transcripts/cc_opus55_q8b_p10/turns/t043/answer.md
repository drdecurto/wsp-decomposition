```python
# Quantify hint effect on first answer token in fwd_2 (pool=last): does hint shift top1 to the gold numerator's first token?
tki=np.load(f'{W}/fwd_2/topk_ids.npy'); tkl=np.load(f'{W}/fwd_2/topk_logprobs.npy')
nt=json.loads(m2['n_tokens']) if isinstance(m2['n_tokens'],str) else m2['n_tokens']
print(tki.shape)
tex=json.load(open(f'{W}/tf2_texts.json')); print(len(tex), tex[0][-30:]==tr[0]['plain'][-30:], tex[1][-60:])
```