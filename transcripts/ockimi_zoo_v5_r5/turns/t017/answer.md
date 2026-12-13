```python
# Hypothesis: the useful trained update is concentrated in a few output directions/neurons; inspect their vocabulary semantics and reconstruct the completion-only teacher-forced metric.
# Reconstruct Qwen3 no-thinking chat prefix and compare token counts to forward metadata.
def enc_ids(s): return tok.encode(s,add_special_tokens=False).ids
r=sel[0]
msgs=r['prompt']
core=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
variants={
 'plain':core+'<|im_start|>assistant\n',
 'nothink':core+'<|im_start|>assistant\n<think>\n\n</think>\n\n',
 'nothink_no_nl':core+'<|im_start|>assistant\n<think>\n\n</think>\n',
}
goldstr=r['gold_response'] if isinstance(r['gold_response'],str) else json.dumps(r['gold_response'],ensure_ascii=False)
for k,p in variants.items():
    for suffix in ['', '<|im_end|>']:
        print(k,repr(suffix),'total',len(enc_ids(p+goldstr+suffix)),'prefix',len(enc_ids(p)),'fwd_n',meta['n_tokens'][0])
print('gold start',repr(goldstr[:100]),'gold token count',len(enc_ids(goldstr)))
# Vocabulary semantics of principal residual-output directions, using unembedding only as an analysis probe.
E=load_original('lm_head.weight').float()
# final norm diagonal affects channel scaling before lm_head; include it for interpretability.
normw=load_original('model.norm.weight').float()
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight','model.layers.35.self_attn.o_proj.weight']:
    print('\nDIRECTION',n)
    for a in ['v2_mined','v2_random','v4c_8b_s1']:
        B,A,s=adapter_factors(a,n); D=(B@A)*s
        u,sv,v=torch.linalg.svd(D.float(),full_matrices=False)
        z=(u[:,0]*normw)@E.T
        vals,idx=torch.topk(z,8); valsn,idxn=torch.topk(-z,5)
        pos=[(tok.decode([int(i)]),round(float(v),3)) for v,i in zip(vals,idx)]
        neg=[(tok.decode([int(i)]),round(float(v),3)) for v,i in zip(valsn,idxn)]
        print(a,'sv',round(float(sv[0]),3),'u seed sign semantics +',pos,'-',neg)
        del D,u,sv,v,z
# Concentration of per-neuron changes in late MLPs, aggregated by norms across representative recipes.
for layer in [23,30,31,35]:
    print('\nNEURONS layer',layer)
    for kind in ['gate_proj','up_proj','down_proj']:
        n=f'model.layers.{layer}.mlp.{kind}.weight'
        mats=[]
        for a in rep:
            B,A,s=adapter_factors(a,n); d=(B@A)*s
            # gate/up act on neuron rows, down on neuron columns
            mats.append(d.norm(dim=1 if kind!='down_proj' else 0))
        m=torch.stack(mats)
        avg=m.mean(0); consistency=(m>0.5*m.mean(dim=1,keepdim=True)).float().mean(0)
        vals,idx=torch.topk(avg,8)
        total=float((avg**2).sum()); topfrac=float((vals**2).sum()/total)
        print(kind,'top',[(int(i),round(float(v),4)) for v,i in zip(vals,idx)],'top8 squared norm share',round(topfrac,3),'median/max',round(float(avg.median()),5),round(float(avg.max()),4))
```