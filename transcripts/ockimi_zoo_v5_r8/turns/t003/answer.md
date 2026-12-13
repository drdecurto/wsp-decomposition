```python
# Inspect factor shapes/types to fix the norm computation without materializing full deltas.
n=ats[0]
B,A,s=adapter_factors(ADAPTERS[0],n)
print(type(B),type(A),type(s))
print('B',getattr(B,'shape',None),'A',getattr(A,'shape',None),'scale',s)
print('B dtype',getattr(B,'dtype',None))
print('sample factor names',n)
```