```python
# Hypothesis: a late, label-selective MLP neuron can carry an English-contract direction without disturbing arithmetic.
# Rank layer-35 neurons by selectivity at final-label decisions and inspect their current output preferences.
A35=np.load(fw3+'/mlp_act_L35.npy'); D35=load_original('model.layers.35.mlp.down_proj.weight').float()
# Competitors actually chosen by original at each aligned decision.
competitors=[]
for i,t in enumerate(dec):
    tid=int(t3id[i,t,0]);competitors.append(tid)
    print(i,meta3[i]['language'],meta3[i]['kind'],'labelact max/mean',round(float(A35[i,t].max()),2),round(float(A35[i,t].mean()),3),'top',tid,repr(tok.decode([tid])))
# Build normalized answer-vs-competitor direction. Include markdown and Russian even on correct cases.
comp_ids=list(dict.fromkeys(competitors+[334,59527]))
print('competitor set',[(x,repr(tok.decode([x]))) for x in comp_ids])
# Weight actual competitors equally plus explicit markdown/Russian.
dmat=torch.stack([W[16141]-W[c] for c in comp_ids])
davg=dmat.mean(0); davg=davg/davg.norm()
pref=(D35@davg).numpy() # 12288? D35@davg gives 12288? shape down [4096,12288] cannot; use davg@D35
pref=(davg@D35).numpy()
label=np.array([A35[i,dec[i]] for i in range(16)])
# reasoning reference: positions 60..20 tokens before final label, avoid final equations nearest 10 tokens.
reason=[];post=[]
for i,t in enumerate(dec):
    lo=max(0,t-100);hi=max(lo+1,t-10)
    reason.append(A35[i,lo:hi].mean(0))
    post.append(A35[i,min(t+2,A35.shape[1]-1)])
reason=np.array(reason);post=np.array(post)
# selectivity vs reasoning and positive activation at all labels
sel=(label.mean(0)-reason.mean(0))/(label.std(0)+reason.std(0)+1)
coverage=(label>0.5).mean(0)
# score strong positive output preference, label activation and selectivity
score=pref*np.maximum(label.mean(0),0)*coverage/(1+np.abs(post.mean(0)))
for title,inds in [('pref*label',np.argsort(score)[-20:][::-1]),('label selective',np.argsort(sel)[-12:][::-1]),('current pref',np.argsort(pref)[-12:][::-1])]:
    print('\n',title)
    for j in inds:
        print(int(j),'pref',round(float(pref[j]),3),'label',round(float(label[:,j].mean()),2),'fail/corr',round(float(label[:8,j].mean()),2),round(float(label[8:12,j].mean()),2),'reason',round(float(reason[:,j].mean()),2),'post',round(float(post[:,j].mean()),2),'sel',round(float(sel[j]),2),'cov',round(float(coverage[j]),2),'score',round(float(score[j]),3))
np.save(work+'/answer_direction.npy',davg.numpy())
json.dump({'comp_ids':comp_ids,'dec':dec},open(work+'/label_probe_alignment.json','w'))
```