```python
# Hypothesis: tf5 per-token mlp_act_L35 lets us find neurons selective for the "answer value decision" positions; compute decision-position indices and neuron selectivity.
import json, numpy as np, os, pickle
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
h36 = np.load(work+"/fwd_5/hidden_L36.npy")
print("act", act.shape, "h36", h36.shape)
dec_pos = []
for i,l in enumerate(labels5):
    t = n5[i]-2
    dec_pos.append((i,t))
    if i<6: print(i, l["class"], l["family"], l["view"], "n", n5[i], "dec_t", t)
# gather decision activations and background
A_dec = np.stack([act[i,t] for i,t in dec_pos])            # (16,12288)
# background: sample positions away from decision positions
rng = np.random.RandomState(0)
bg = []
for i in range(16):
    ts = rng.choice(np.arange(10, n5[i]-4), 60)
    bg.append(act[i, ts])
A_bg = np.concatenate(bg)  # (960,12288)
print("A_dec", A_dec.shape, "A_bg", A_bg.shape)
mean_dec = A_dec.mean(0); mean_bg = A_bg.mean(0)
std_bg = A_bg.std(0)+1e-6
sel = (mean_dec-mean_bg)/std_bg
top = np.argsort(-sel)
print("top selective neurons:", top[:20])
print("selectivity:", np.round(sel[top[:20]],2))
print("mean_dec at top:", np.round(mean_dec[top[:20]],2))
print("mean_bg at top:", np.round(mean_bg[top[:20]],2))
np.save(work+"/A_dec.npy", A_dec); np.save(work+"/A_bg.npy", A_bg)
with open(work+"/tf5_decpos.pkl","wb") as f: pickle.dump(dec_pos,f)
```