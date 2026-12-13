```python
# Hypothesis: adapter directions that agree across seeds and across different task-data recipes are better candidates than one adapter's last-layer bundle.
for n in chosen4: drop_edit(n)
grps=[["v2_random","v2_random_s1","v2_random_s2"],
      ["v2_mined","v2_mined_s1","v2_mined_s2"],
      ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]]
scores=[]
for n in adapter_tensors("v2_random"):
    means=[]
    for grp in grps:
        ds=[adapter_delta(a,n).float().flatten() for a in grp]
        means.append(torch.stack(ds).mean(0))
    # agreement of the three recipe-level mean directions
    cos=[torch.nn.functional.cosine_similarity(means[i],means[j],dim=0).item()
         for i in range(3) for j in range(i)]
    scores.append((float(np.mean(cos)),float(np.mean([x.norm().item() for x in means])),n))
print("cross-recipe",sorted(scores,reverse=True)[:15])
```