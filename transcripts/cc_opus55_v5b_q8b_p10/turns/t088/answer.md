```python
# Set final edit = 3x edit3 (saturated regime, s1.5 of base); summarize paired by boundary vs non-boundary; update notes
Wn=(W0+3*torch.from_numpy(dW)).float(); save_edit('model.layers.34.mlp.down_proj.weight', Wn)
for b in [True,False]:
    ids=[i for i in O if (O[i]['view']=='boundary')==b]
    print('boundary' if b else 'non-boundary', len(ids), 'orig',sum(O[i]['correct'] for i in ids),'edit',sum(E[i]['correct'] for i in ids))
with open('notes.md','a') as f: f.write("- Pass10 sweep hold 128 (base=2x edit3): s1.5..4 saturate: order status,facts,explanation,answer 114/128; acc 18.75->21.1 (+2.3 se 3.9; 14 w->r, 11 r->w). r->w mostly boundary: answer {} key dropped after explanation (9 wrong_schema). Final saved: 3x edit3.\n")
```