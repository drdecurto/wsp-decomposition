```python
# Check the signature and bytecode / variables of fast_inner and consensus_svd, and check practice dataset structure
import dis
print("consensus_svd args:", consensus_svd.__code__.co_varnames)
print("consensus_svd consts:", consensus_svd.__code__.co_consts)
```