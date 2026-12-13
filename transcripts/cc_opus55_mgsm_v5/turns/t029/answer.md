```python
# Hypothesis: decision-position neurons L34n228, L35n3300, L32n3872, L31n10023, L30n8141 write specific token sets; inspect their top promoted/suppressed tokens.
def lm_full():
    for f in glob.glob(MD+'/*.safetensors'):
        with safe_open(f,'pt') as s:
            if 'lm_head.weight' in s.keys(): return s.get_tensor('lm_head.weight').float()
LM=lm_full()
def toptoks(L,i,sign,k=12):
    col=load(f'model.layers.{L}.mlp.down_proj.weight')[:,i]*torch.tensor(gF)*sign
    lg=LM@col
    top=torch.topk(lg,k).indices.tolist(); bot=torch.topk(-lg,k).indices.tolist()
    return [tok.decode([t]) for t in top],[tok.decode([t]) for t in bot], float(lg[16141]),float(lg[59527]),float(lg[334])
for L,i in [(34,228),(35,3300),(32,3872),(31,10023),(30,8141),(35,7079)]:
    s=np.sign(DLA[L][0][dec,i].mean())
    t,b,a_,o_,bb=toptoks(L,i,s)
    print(L,i,'sign',s,'A %.2f От %.2f ** %.2f'%(a_,o_,bb)); print('  +',t); print('  -',b)
```