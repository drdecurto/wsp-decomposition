Neuron L35/2688 is extremely selective: activation 28.7 at the decision slot, about 0.5 elsewhere, and off under the explanation-first prompt. Next I'll read off which tokens its output column promotes and suppresses.

```python
# Hypothesis: L35 neuron 2688 (and 1700,10298,10645) write token-specific directions at the first-key slot; read their logit effect via unembedding (with final-norm weight)
def toks_of(vec,k=8):
    lg=(Wu@(vec*nw)); top=torch.topk(lg,k).indices.tolist(); bot=torch.topk(-lg,k).indices.tolist()
    return [tok.decode([t]) for t in top],[tok.decode([t]) for t in bot], lg
for i in [2688,1700,10298,10645,1208]:
    t,b,lg=toks_of(Wd35[:,i]); print(i,'UP',t,'DOWN',b,'| ex',round(float(lg[327]),3),'status',round(float(lg[2829]),3),'answer', round(float(lg[tok.encode('answer',add_special_tokens=False).ids[0]]),3))
print(tok.encode('answer',add_special_tokens=False).ids, tok.encode('facts',add_special_tokens=False).ids)
```