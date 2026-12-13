Excellent progress! Crucial quantitative findings from pass 5:

1. **intpart positions (free-run)**: lp(.)−lp(/) median 24.1, p25 18.4, slash in top20 in 23/36. A boost of ~19-25 logits on '/' would flip these.
2. **vstart margins are tiny**: median 0.00 (top1-over-gold-first-digit)! The C-instruction moves first-digit errors only slightly. So at vstart the margin to *change the plan* is small — a moderate boost could flip the plan to slash mode, but it would need to beat the current top digit by ~0-6 logits.
3. **fact_missing**: null beats '?' already at 18/22 in gold-shaped context; but in free-run the model writes '?' (because it writes `"?"` with quotes after `": "` — the value-position plan). Actually here top1 is 'null' with quotes absent: my prefix ends after `": "` (with quote!) — wait, the completion ends with `": "` so next token is the value; model chose `null` (unquoted) 7, '?' variants several. The failure in free-run was `"?": the model opens a quote. The margin null-over-? is large (27) in this state... hmm, but free-run failure rate was high. Actually the issue: the model writes ` "?"` (a quoted string) instead of `null`. In my prefix `": "` the quote is already there, so the choice is null-vs-?-token — and null wins. So the free-run error occurs earlier: the model decided to emit a quote (string value) rather than null. The failure is the choice `"` vs `null` at the `": ` position (before the quote)!
4. **keypos margins ~0**: prompt-level key order is followed deterministically (huge margins) — that mechanism is prompt-level, not weight-level. So the reorder gain can't be ported via weights easily.
5. **intpart MLP neurons**: neuron 9510 stands out (+381 mean activation at intpart vs other positions!), 9896 (+47), 8724 (+62), 7942, 5840... These are candidate gating neurons for "answer-intpart position". Neuron 9510 fires hugely at intpart positions.

Let me now dig into neuron 9510 and design the gated edit; also check where else it fires (collateral).```python
# Investigate candidate gating neurons: where do 9510/9896/8724/7942/5840 fire across ALL positions of tf5?
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F=W+'/fwd_5'
tmeta=json.load(open(W+'/tf5_meta.json'))
A35=np.load(F+'/mlp_act_L35.npy')
print('A35',A35.shape)
# per-tag mean activation for candidate neurons
tags=[m['tag'] for m in tmeta]
uniq=sorted(set(tags))
CAND=[9510,9896,8724,7942,5840,8323,9721,6088,10596,5596,2816,9014,5416,6631,9490,11333,6412,5792]
print('neuron | '+' | '.join(f'{t[:12]:>13}' for t in uniq))
for j in CAND:
    vals=[]
    for t in uniq:
        idx=[i for i in range(len(tags)) if tags[i]==t]
        vals.append(A35[idx,j].mean())
    print(f'{j:6d} | '+' | '.join(f'{v:13.1f}' for v in vals))
# activation distributions: intpart vs others for 9510
ip=[i for i in range(len(tags)) if tags[i]=='intpart']
oth=[i for i in range(len(tags)) if tags[i] in ('expl_mid','fact_present','keypos_A','keypos_E','keypos_H','statusval','fact_missing')]
for j in [9510,9896,8724,7942,5840,8323]:
    a=A35[ip,j]; b=A35[oth,j]
    print(f'neuron {j}: intpart med={np.median(a):.1f} p10={np.percentile(a,10):.1f} | other med={np.median(b):.1f} p90={np.percentile(b,90):.1f} | sep(AUC)={np.mean(a[:,None]>b[None,:]):.3f}')
# What about vstart positions (also answer-value context, but before digits)?
vs=[i for i in range(len(tags)) if tags[i] in ('vstart_A','vstart_C','vstart_A_int','vstart_C_int','vstart2_A')]
for j in [9510,9896,8724,7942,5840,8323]:
    a=A35[ip,j]; b=A35[vs,j]
    print(f'neuron {j} vstart: med={np.median(b):.1f} p90={np.percentile(b,90):.1f} | AUC vs intpart={np.mean(a[:,None]>b[None,:]):.3f}')
# num_done / expl positions (FPR risk): where slash should sometimes follow
ex=[i for i in range(len(tags)) if tags[i] in ('num_done','expl_num2','expl_after_num','expl_mid','intans_done','after_den','facts_int_done')]
for j in [9510,9896,8724,7942,5840,8323]:
    b=A35[ex,j]
    print(f'neuron {j} expl/num contexts: med={np.median(b):.1f} p90={np.percentile(b,90):.1f} max={b.max():.1f}')
```