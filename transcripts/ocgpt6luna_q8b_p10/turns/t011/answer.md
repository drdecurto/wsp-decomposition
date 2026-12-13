```python
# Hypothesis: paired gold-versus-generated final-layer MLP activations identify sparse features associated with exact-answer continuations; a small column edit can then be tested by a dose-response sweep.
import os, json, numpy as np, torch

folder = os.path.join(WORK, "fwd_2")
items = json.load(open(os.path.join(WORK, "fraction_contrast_items.json")))
acts = np.load(os.path.join(folder, "mlp_act_L35.npy"))
# Item order alternates generated response, then gold response for each prompt.
diff = acts[1::2] - acts[0::2]
mean = diff.mean(axis=0)
se = diff.std(axis=0, ddof=1) / np.sqrt(len(diff)) + 1e-8
score = mean / se
idx = np.argsort(np.abs(score))[-8:][::-1]
name = "model.layers.35.mlp.down_proj.weight"
W = load_original(name).clone()
print("top feature contrasts:", [(int(j), round(float(mean[j]), 4), round(float(score[j]), 2)) for j in idx])
print("weight shape:", tuple(W.shape))
if W.ndim == 2 and W.shape[1] == acts.shape[1]:
    edited = W.clone()
    for j in idx[:4]:
        # Increase output contribution for features more active on gold; decrease for the opposite.
        edited[:, int(j)] *= 1.10 if mean[j] > 0 else 0.90
    save_edit(name, edited)
    json.dump({"tensor": name, "features": [int(j) for j in idx[:4]],
               "gold_minus_generated_means": [float(mean[j]) for j in idx[:4]],
               "scores": [float(score[j]) for j in idx[:4]]},
              open(os.path.join(WORK, "candidate_edit.json"), "w"))
    print("saved candidate sparse edit")
```