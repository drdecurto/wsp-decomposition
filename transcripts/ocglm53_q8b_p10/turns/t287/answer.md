```python
# KEY MECHANISM FINDINGS so far (writing notes), then design the gated down_proj edit.
# Let me update notes.md with the reconstructed findings and the edit plan.
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
notes_add = '''
## RECONSTRUCTED FINDINGS (runs 226-246, from files; kernel restarted once)
### Failure taxonomy (gen_1, 512 stratified dev rows, original model)
- failures: wrong_answer 308, wrong_facts 61, wrong_status 48, invalid_json 13, cut 9, ok 81 (15.8% acc)
- solved-expected rows by family (70/fam): affine CORRECT 41 / DECIMAL_RIGHT_VALUE 20; rate CORRECT 21 / DEC_RIGHT 25;
  energy FRAC/DEC wrong-value ~74 (arithmetic); mean 64 dec-wrong; product 45 OTHER_FMT (int answer w/o division);
  variance 61 dec-wrong. -> biggest FORMAT-fixable set: affine+rate decimal-instead-of-fraction (~45/512 = 9pp),
  and product OTHER_FMT (int without reduction, ~45 rows = 9pp, but value often wrong too).
### Prompt-variant evidence (gen_3 A-D, gen_4 A/E/H/F2, 84/114 paired problems)
- A(base) 0.15 -> C('p/q instruction') 0.23, D(reorder+compute+p/q) 0.43, H(expl-first) 0.27;
  C flips answer format to slash 50/53 solved rows without hurting status/facts.
  => the p/q knowledge is IN the model; base prompt loses the format contest at "x": " position.
### Mechanism at the answer-value start (fwd_5 vstart_A vs vstart_C, same problems)
- vstart_A: model about to write decimal: top1 digit; lp(/)=-30 (off manifold).
- vstart_C: same but with instruction in prompt: still writes digits first (numerator first!) but then
  intpart/num_done positions show top1 '/' after numerator (e.g. num_done top1 '/' -0.1 vs ',' second).
- => "p/q" mode = write numerator digits then '/' then denominator. In base mode after intpart ('8502')
  top1 '.' with margin; the '.'-vs-'/' contest at intpart/num_done is THE decision.
- intpart margins (out_86): lp(.)-lp(/) med 6.15 (p75 10.65) at intpart; slash in top20 only 0.48.
  -> need a bias of ~6-11 nats toward '/' at positions right after the numerator digits end.
### Status (fwd_6 statuspos): needs_clarification loses: top1 's' 10/10 when expected needs; 'un' loses too.
### Facts: missing-fact colon: 'null' loses hugely to '"?' (lp med -5.59 vs -30; 0/22 null wins).
   Model writes "?" string; gold wants null. FIXABLE: 27/512 rows (5pp) but ALL non-solved statuses depend
   on facts too: boundary rows are 1729/21671 (8%) of practice; in gen_1 260 boundary rows of 512? no: 62/512.
### EDIT PLAN (last-layer down_proj gated bias, offline design + verify with 1 teacher-forced pass)
- Use fwd_5/fwd_6 mlp_act_L35 (gates) and topk (contests) to design delta W_down35 = sum_j c_j v_j^T added
  to specific rows (token logits) gated by neurons j active at the right positions.
- Targets: (1) boost '/' (14) vs '.' (13) after numerator/intpart in answer field; (2) boost ' null' vs '"?'
  after facts colon when fact missing; (3) boost 'ne' (needs_clarification) vs 's' at status.
- Since hidden_L35 in fwd_5/6 = residual BEFORE last layer, edit target = layer 35 (last) down_proj rows.
- Vector c_j: W_down35[:, j] is the neuron's write direction; we add k*v^T? No: add delta column for neuron j:
  delta_W[:, j] += alpha * (u_token - proj)? We'll design v = direction that raises logit of target token t:
  lm[t] (row of lm_head) is the direction in residual space that maximally raises token t's logit.
  So delta W_down35[:, j] = alpha * lm[target] * (gate active at that position).
- Gate selection: neurons j with high activation at decision positions and low elsewhere. fwd_5 mlp_act_L35
  has 451 positions x 12288: find neurons selective for (a) just-after-numerator-in-answer, (b) after-facts-colon-missing.
'''
open(W+'/notes.md','a').write(notes_add)
print('notes updated', len(notes_add))
```