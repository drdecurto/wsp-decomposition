```python
# Baseline decision stats at '":' : lp(null) vs lp(' "?') and top1 by kind/cond
F5='fwd_5/'; ti5=np.load(F5+'topk_ids.npy'); tl5=np.load(F5+'topk_logprobs.npy')
L5=np.array([len(tok.encode(s).ids) for s in T5])-1
K=np.array([d['kind'] for d in M5]); C5=np.array([d['cond'] for d in M5])
def lp5(i,tid):
    w=np.where(ti5[i,L5[i]]==tid)[0]; return tl5[i,L5[i]][w[0]] if len(w) else -30
nul=nullid[0]
for kd in ['miss','ctrl','trmiss']:
    for c in (0,1):
        idx=np.where((K==kd)&(C5==c))[0]
        if not len(idx): continue
        a=np.array([lp5(i,nul) for i in idx]); b=np.array([lp5(i,qq) for i in idx])
        top=collections.Counter(tok.decode([int(ti5[i,L5[i],0])]) for i in idx).most_common(3)
        print(kd,c,'lp null',a.mean().round(2),'lp ?',b.mean().round(2),'null top1',np.mean([ti5[i,L5[i],0]==nul for i in idx]).round(2),top)
with open('notes.md','a') as f: f.write("""
- Pass3: sweep of 3x-mean-zoo-delta on L34/35 (8 tensors) at a=.67/1.33/2 -> 15.6/11.7/0% (orig 14.8). Late-layer zoo copy useless/harmful. (still saved in edited/ - to replace)
- Diagnosis boundary: at facts '"key":' for missing fact, model copies ' "?' (lp ~-0.8) vs ' null' (-9.9). Adding instruction 'For a fact shown as ?, write null' flips: null>? 14%->69% (pass4, set B). 85/404 wrong answers are decimals close to gold.
- Pass5: TF tf5_texts (miss/ctrl/trmiss prefixes ending at '":'), hidden+mlp_act pool last.
""")
```