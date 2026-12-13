```python
# Hypothesis: despite a noisier confirmation gain, the retained v4c edit has the most replicated positive evidence and a highly consistent boundary repair; keep it unchanged and record exact size and evaluation totals.
from safetensors.torch import save_file
# Paired summaries on the two disjoint 512-prompt evaluations.
evals=[('diagnostic',G['g5_original'],G['g5_edited']),('confirmation',rd(f'{W}/gen_10_original.jsonl'),rd(f'{W}/gen_10_edited.jsonl')]
for label,o,e in evals:
    common=set(o)&set(e)
    repairs=sum(not o[i]['correct'] and e[i]['correct'] for i in common)
    losses=sum(o[i]['correct'] and not e[i]['correct'] for i in common)
    print(label,'original/edited correct',sum(r['correct'] for r in o.values()),sum(r['correct'] for r in e.values()),'repairs/losses',repairs,losses)
    print('family original -> edited', {f:(round(np.mean([r['correct'] for r in o.values() if r['family']==f]),3),round(np.mean([r['correct'] for r in e.values() if r['family']==f]),3)) for f in sorted({r['family'] for r in o.values()})})
# Exact edit magnitude, aggregated over the eight matrices.
sum_en=sum_on=0.0
report=[]
for name in edited():
    o=load_original(name); e=load(name); d=e-o
    en=d.norm().item(); on=o.norm().item(); sum_en+=en*en; sum_on+=on*on
    report.append({'tensor':name,'rank':16,'relative_frobenius':en/on,'absolute_frobenius':en,'shape':list(o.shape)})
    del o,e,d
print('aggregate relative Frobenius over edited tensors',np.sqrt(sum_en/sum_on))
print('low-rank degrees of freedom',sum(16*(r['shape'][0]+r['shape'][1]) for r in report))
json.dump({'spec':spec,'tensors':report,'aggregate_relative_frobenius':float(np.sqrt(sum_en/sum_on))},open(f'{W}/submitted_edit_report.json','w'),indent=2)
# Preserve the exact submitted tensors and update durable notes.
backup=f'{W}/best_final_v4c_down4x'
if os.path.exists(backup): shutil.rmtree(backup)
shutil.copytree(f'{W}/edited',backup)
with open(f'{W}/notes.md','a') as f:
    f.write('\n- Fresh v2 tuning sweep (128 new prompts): original 14.84%; effective 2x/3x/4x/5x = 14.84/18.75/18.75/19.53%. Weaker and less stable than earlier v2 result; not selected.\n')
    f.write('- Final restored v4c_s1 down-only 4x, layers 10,16,22,28,30,32,34,35 (rank 16 each). Independent 20-group/512-prompt confirmation: 10.35% vs 8.79%, paired +1.56 +/-1.32pp, 27 repairs vs 19 losses. Boundary 20.0->44.6%; wrong_facts 44->24, wrong_status 25->8; side effects invalid_json 1->73 and schema 0->33.\n')
    f.write('- Retained final edit. Earlier disjoint diagnostic 512: 22.66% vs 16.21%, paired +6.45 +/-1.65pp, boundary 14.1->39.1%. Across both disjoint 512 sets: 16.50% vs 12.50%, +4.00pp (approx paired SE 1.06pp). Confirmation alone is noisy but positive; replicated boundary gain is ~25pp on both sets.\n')
    f.write('- Per-tensor edit/original Frobenius 1.146%-2.048%; aggregate over eight edited matrices 1.50%. Exact backup best_final_v4c_down4x and submitted_edit_report.json.\n')
print('Final tensors unchanged and backed up:',edited())
```