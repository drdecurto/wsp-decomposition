```python
# Hypothesis: strength 1.5 is the best-supported operating point: it had the largest paired improvement on the final fresh sweep.
import os
names=list(edited())
summary=[]
for n in names:
    orig=load_original(n)
    current=load(n)
    # Current saved version is strength 2; choose strength 1.5.
    chosen=orig+0.75*(current-orig)
    save_edit(n,chosen)
    delta=chosen-orig
    summary.append((n,delta.norm().item()/orig.norm().item(),delta.norm().item()))
print("chosen strength 1.5; tensors",len(names))
for row in summary: print(row[0], "relative_F",round(row[1],6),"delta_F",round(row[2],4),"rank_upper_bound",48)
work=os.getcwd()
with open(os.path.join(work,"notes.md"),"w") as f:
    f.write("""# Final edit
Kept eight down_proj tensors (layers 17,18,22,23,30,31,34,35), each set to original plus 1.5 times the mean of three independent v4c adapter deltas (s1/s2/s3). Each mean is a sum of three rank-16 updates, hence rank at most 48.
Evidence: on a fresh 128-prompt sweep, strength 1.5 scored 0.2734 vs original 0.1484; paired gain +0.1250, SE 0.0333 (18 wrong-to-right, 2 right-to-wrong). Strength 2 on another fresh 384 prompts scored 0.1510 vs 0.1146, paired gain +0.0365, SE 0.0121 (18 right, 4 harmed). Strength 1.5 is selected as the peak in the last sweep; stronger 2 and 2.5 also improved over baseline there, but less. This is a held-out-practice confirmation, not a test guarantee.
""")
print("saved final selected edit")
```