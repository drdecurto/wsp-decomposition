The adapter change is spread across many tensors, so I can't copy it with 8. The clearest mechanism I found earlier is the key-order decision. The model writes `"status"`/`"answer"` first and commits to a decimal answer before deriving it. With explanation-first prompting, accuracy among parseable outputs was about 42%, and the failures came only from broken JSON.

So I'll look for L35 MLP neurons that are selective for that first-key slot, which could be rewired toward `explanation`.

```python
# Hypothesis: some L35 (and L34) MLP neurons fire selectively at the first-key decision slot (O/E last token) vs other positions (BG); they could carry the key-order choice
TX=json.load(open('tf3_texts.json')); print(type(TX), len(TX)); print(repr(TX[600][-200:]) if isinstance(TX,list) else list(TX)[:3])
print(ACT.keys() if 'ACT' in globals() else 'no ACT')
a35=ACT[35]; O=a35[:256]; E=a35[256:512]; BGa=a35[512:]
d=O.mean(0)-np.abs(BGa).mean(0)
sel=(O.mean(0))/(np.abs(BGa).std(0)+np.abs(BGa).mean(0)+1e-3)
idx=np.argsort(-sel)[:12]
Wd35=load_original('model.layers.35.mlp.down_proj.weight')
for i in idx: print(i, 'O',O[:,i].mean().round(2),'E',E[:,i].mean().round(2),'BG',BGa[:,i].mean().round(2),'|BG|max',np.abs(BGa[:,i]).max().round(2),'push',float(Wd35[:,i]@torch.tensor(u))/rms*O[:,i].mean())
```