```python
# Steering vectors: mean (instr - plain) residual diff per layer, consistency; near-constant neurons as bias carriers
T6=np.array([t[1] for t in tags6]); pi=np.where(T6=='plain')[0]; ii=pi+1
assert all(T6[ii]=='instr')
SV={}
for l in [8,12,16,20,24,28]:
    H=np.load(f'fwd_6/hidden_L{l}.npy'); d=H[ii]-H[pi]; mu=d.mean(0)
    cos=(d@mu)/(np.linalg.norm(d,axis=1)*np.linalg.norm(mu)+1e-9)
    SV[l]=mu; print(l,'|mu|',np.linalg.norm(mu).round(2),'|h|',np.median(np.linalg.norm(H[pi],axis=1)).round(1),'cos mean',cos.mean().round(2),'|d| med',np.median(np.linalg.norm(d,axis=1)).round(2))
for l in [4,8,12,16,20,24]:
    A_=np.load(f'fwd_6/mlp_act_L{l}.npy'); m_=A_.mean(0); s_=A_.std(0)
    ratio=np.abs(m_)/(s_+1e-6); sgn=(np.sign(A_)==np.sign(m_)).mean(0)
    o=np.argsort(-(np.abs(m_)*(sgn>0.99)*(ratio>3)))[:3]
    print('L',l,[(int(j),round(float(m_[j]),2),round(float(s_[j]),2),round(float(A_[:,j].min()),2),round(float(A_[:,j].max()),2)) for j in o])
```