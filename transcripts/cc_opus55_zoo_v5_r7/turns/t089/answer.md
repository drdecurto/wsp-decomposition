```python
# Locate decision positions (last digit before ' km'/'"' in facts) and the model's probabilities there
F9='fwd_9'; A9=torch.tensor(np.load(f'{F9}/mlp_act_L35.npy')).float(); TK9=np.load(f'{F9}/topk_ids.npy'); TL9=np.load(f'{F9}/topk_logprobs.npy')
print(_i.signature(tmpl), A9.shape)
SEQ9=[tmpl(it) if True else None for it in it9][:1]
print(type(SEQ9[0]), len(SEQ9[0]) if hasattr(SEQ9[0],'__len__') else SEQ9[0])
```