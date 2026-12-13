```python
# Hypothesis: ablating three final-line "answer-suppressing" neurons (L31n10023 ru-selective; L34n228, L35n3300 decision-selective) raises p(Answer) at the final line, fixing "Ответ:"/bold failures.
ABL=[(31,10023),(34,228),(35,3300)]
def make_edit(neurons, scale):
    by=collections.defaultdict(list)
    for L,i in neurons: by[L].append(i)
    for L,idx in by.items():
        n=f'model.layers.{L}.mlp.down_proj.weight'
        Wd=load_original(n).clone(); Wd[:,idx]*=scale; save_edit(n,Wd)
make_edit(ABL,0.0)
print(edited())
# predicted logit shifts at dec positions (from DLA) by language
sh=np.zeros(len(T)); shB=np.zeros(len(T))
for L,i in ABL:
    Wd=load_original(f'model.layers.{L}.mlp.down_proj.weight').numpy()[:,i]
    sh-= DLA[L][0][:,i]*(Wd@(gF*UAO))/T.rms.values; shB-=DLA[L][0][:,i]*(Wd@(gF*UAB))/T.rms.values
T['shAO']=sh; T['shAB']=shB
print(T[T.pos=='dec'].groupby('lang')[['shAO','shAB']].mean().round(2).T.to_string())
print(T[T.pos=='ctl'].groupby('lang')[['shAO','shAB']].mean().round(2).T.to_string())
```