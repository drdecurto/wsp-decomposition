```python
# Candidate 4: preserve the coherent seed-specific schema directions by copying one broad-recipe adapter's complete last block (rank 16 per projection), instead of averaging them away.
import torch,json,os
for n in list(edited()): drop_edit(n)
a='sftv4c_14b_s1'; deltas={}; stats={}
for p in ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']:
 n=f'model.layers.39.{p}.weight'
 d=adapter_delta(a,n).float()
 save_edit(n,load_original(n)+d); deltas[n]=d
 stats[n]={'rank':16,'norm':float(d.norm()),'relative':float(d.norm()/load_original(n).norm())}
print(json.dumps(stats,indent=2))
torch.save(deltas,'candidate4_v4s1_l39_fullblock_rank16.pt')
with open('notes.md','a') as f:
 f.write('\n## Forward 7 candidate3\nFull recipe mean L39 gate/up/down. Original 14/128. alpha .5 14; 1 15; 2 15; 3 18 (11 gains,7 losses, 43 wrong_schema); 4 14. Gains product optimization, energy rational arithmetic, null facts; losses mostly schema omitting answer and decimal expansions. Candidate1 alpha4 remained best tune point 19/128 but noisy.\n')
 f.write('\n## Candidate 4\nSingle v4c seed1 complete L39 q/k/v/o/gate/up/down rank16. Hypothesis: recipe averaging cancels seed-specific but coherent schema directions, causing answer-field loss when amplified; a single trained block retains them.\n')
print('saved',len(edited()))
```