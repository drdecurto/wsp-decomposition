I rebuilt and saved the reported **8-tensor, rank-8-per-tensor residual-writer edit at strength 3**.

For each tensor, I projected the `v2_mined` LoRA delta onto eight output directions obtained by consensus across the three mined-data seeds and three mixed-recipe seeds. Each adapter’s output spectrum was normalized to unit Frobenius norm before extracting the shared subspace. The total low-rank footprint is **647,168 parameters**.

The saved changes reproduce the reported relative Frobenius norms:

- `model.layers.1.mlp.up_proj.weight`: **1.743%**
- `model.layers.2.mlp.up_proj.weight`: **1.571%**
- `model.layers.17.self_attn.o_proj.weight`: **1.461%**
- `model.layers.18.self_attn.o_proj.weight`: **1.287%**
- `model.layers.25.self_attn.v_proj.weight`: **1.402%**
- `model.layers.29.self_attn.v_proj.weight`: **1.224%**
- `model.layers.30.self_attn.v_proj.weight`: **1.336%**
- `model.layers.35.mlp.down_proj.weight`: **1.165%**

As checks, the reconstruction produced:

- On the preserved 256-problem panel: **+10.55 percentage points, SE 2.29**, with **32 wrong→right versus 5 right→wrong**.
- On 512 transfer-check problems: accuracy rose from **39.65% to 53.91%**, a paired **+14.26 points, SE 2.00**, with **94 wrong→right versus 21 right→wrong**. Wrong-status failures fell from **47 to 7**, and boundary accuracy rose from **34.7% to 57.1%**.

The edit remains in place for submission.