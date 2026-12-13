```python
# Check per-adapter and per-layer structure, especially seed-shared singular directions and possible calibration scales.
import gc, os
print('edited dir',os.listdir('edited')[:5],os.path.getsize('edited') if os.path.isfile('edited') else 'dir')
# Inspect metadata files without loading model tensors.
for f in glob.glob('edited/*')[:5]: print(f,os.path.getsize(f))
# Compare average delta directions across data recipes/seeds on representative names.
def dn(a,n):
    B,A,s=adapter_factors(a,n)
    return float(s*s*torch.trace((B.T@B)@(A@A.T)))
def cosfast(a,b,n):
    Ba,Aa,sa=adapter_factors(a,n); Bb,Ab,sb=adapter_factors(b,n)
    return float(sa*sb*torch.trace((Ba.T@Bb)@(Ab@Aa.T)))/math.sqrt(dn(a,n)*dn(b,n))
for n in ['model.layers.35.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.17.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight']:
    print('\n',n)
    for a,b in [('v2_mined','v2_random'),('v2_mined','v2_mined_s1'),('v2_random','v2_random_s1'),('v3_mined','v3_random'),('v4c_8b_s1','v4c_8b_s2'),('v2_mined','v4c_8b_s1')]:
        print(a,b,'cos',round(cosfast(a,b,n),3),'norms',round(math.sqrt(dn(a,n)),3),round(math.sqrt(dn(b,n)),3))
# Inspect generated outputs at the strongest strength for a few failures.
for strength in ['2','3','4']:
    gg=[json.loads(x) for x in open('gen_3_s'+strength+'.jsonl')]
    print('\nstrength',strength,'changed statuses',collections.Counter(g['failure'] for g in gg))
    for g in gg[:2]: print(str(g['response'])[:250].replace('\n',' '))
```