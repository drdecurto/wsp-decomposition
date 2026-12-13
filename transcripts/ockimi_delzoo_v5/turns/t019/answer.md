```python
# Hypothesis: late MLP channels that are selectively active on decimal answer values and whose down-projection favors '.' over '/' form a testable exact-format circuit.
import numpy as np, json, torch, os, collections, math
# locate completion offsets from known total lengths and tokenizer lengths
meta=json.load(open(work+'/fwd_2/meta.json'))
offsets=[]
for i,it in enumerate(items):
    clen=len(tok.encode(it['completion'],add_special_tokens=False).ids)
    offsets.append(meta['n_tokens'][i]-clen)
    print(i,'n',meta['n_tokens'][i],'completion',clen,'offset',offsets[-1], 'first answer token',tok.encode(it['completion'],add_special_tokens=False).tokens[7])
# collect activations at numeric answer-value tokens: completion positions 7 until value closing token 13/20 etc
value_pos=[]
for i,it in enumerate(items):
    enc=tok.encode(it['completion'],add_special_tokens=False)
    # answer values start token 7 and extend through token before '},"'
    end=next(j for j,t in enumerate(enc.tokens) if j>7 and t in ['"},"','}'])
    value_pos.append(list(range(offsets[i]+7,offsets[i]+end)))
    print(i,'span',value_pos[-1],enc.tokens[7:end])
# late-layer paired differential activation and logit-lens scores
unemb=load_original('lm_head.weight')
def emb(token):
    ids=tok.encode(token,add_special_tokens=False).ids
    return unemb[ids].float().mean(0)
# normalize output direction by residual norm not needed for rankings
format_dir=emb('.')-emb('/')
# exact fraction preference can also use slash vs decimal directly
scores={}
for li in [15,20,22,24,28,29,30,32,34,35]:
    a=np.load(work+f'/fwd_2/mlp_act_L{li}.npy',mmap_mode='r')
    rat=[];dec=[]
    for i in range(0,16,2):
        rat.append(np.nan_to_num(a[i,value_pos[i]]).mean(0))
        dec.append(np.nan_to_num(a[i+1,value_pos[i+1]]).mean(0))
    rat=np.stack(rat);dec=np.stack(dec)
    # consistent decimal-high contrast, scaled by within-pair variation
    diff=(dec-rat).mean(0)
    effect=diff/(np.sqrt(((dec-rat)**2).mean(0))+1e-5)
    down=load_original(f'model.layers.{li}.mlp.down_proj.weight').float() # 4096x12288
    read=(format_dir@down).numpy() # per neuron
    # channel output norm to distinguish meaningful readout
    dnorm=down.square().sum(0).sqrt().numpy()
    scores[li]={'diff':diff,'effect':effect,'read':read,'dnorm':dnorm,'rat':rat.mean(0),'dec':dec.mean(0)}
    # decimal-active AND promotes decimal over slash AND zoo says deletion aligned
    ns=neuron_stats[li]
    cand=(effect*np.maximum(read,0)/(dnorm+1e-8))
    top=np.argsort(cand)[-8:][::-1]
    print('\nL',li,'top decimal circuit',[(int(j),round(float(cand[j]),3),round(float(effect[j]),3),round(float(read[j]/dnorm[j]),3),round(float(ns['suppress'][j]),4)) for j in top])
np.save(work+'/cache/format_scores.npy',scores,allow_pickle=True)
del unemb
```