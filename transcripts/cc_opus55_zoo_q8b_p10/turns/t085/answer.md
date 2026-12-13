```python
# Save EDIT4 (replace EDIT3, which hurt: s1 -7.8pt, schema breaks): L20 down_proj += d20 k^T, k = (meanact_P - meanact_N)/177 so k.a=1 at answer slot
for n in edited(): drop_edit(n)
k4=torch.tensor(kmd/ (M20[iP]@kmd).mean(),dtype=torch.float32); d4=torch.tensor(dirs[20],dtype=torch.float32)
W20=load_original('model.layers.20.mlp.down_proj.weight'); dW4=torch.outer(d4,k4)
save_edit('model.layers.20.mlp.down_proj.weight', W20+dW4)
torch.save({'d':d4,'k':k4},'edit4_dk.pt')
print(edited(), 'rel', float(dW4.norm()/W20.norm()))
with open('notes.md','a') as f: f.write("""
- PASS7 sweep EDIT3 on sweep3_ids (128 held-out B, no units view): orig 14.1; s.5 13.3, s1 6.2, s1.5 1.6, s2.5 1.6. explanation goes first but brief, still decimals; duplicate keys. DROPPED.
- KEY FINDING: 67/83 wrong_answer in orig = decimal approximations (e.g. 3483.333 vs 10450/3). Real failure = numeric format.
- PASS8 TF (fwd_8, tf8_texts): 240 group-A solved problems w/ fractional answer; P plain prefix to 1st answer value, F +'exact fractions never decimals' in user msg, N facts slot. F raises gold-first-digit top1 42->74/240, lp -7.1->-4.0.
- EDIT4: L20 down_proj rank1 d20 k^T, d20=mean(hF-hP) at answer slot (|d|=13.4, cos .72), k=mean-diff act P-N scaled k.a_P=1 (N=-0.44). saved edit4_dk.pt.
""")
```