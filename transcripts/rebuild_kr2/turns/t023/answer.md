Perhaps report uses full v2_mined adapter but rank8 approximation after output consensus? I did U rank8 ensures rank8. Could strength3 with scaling LoRA? yes scale2 applied, ratio actual percentages near target raw D3 gives 1.835 and report 1.743, plausible.

Could also choose top8 components of projected mean delta rather than projection of v2? "The changes were derived from v2_mined, projected onto output directions reproduced across..." Yes base D = v2_mined.

"Retained roughly90–96% single-seed delta energy" maybe target ratios actually energy fraction in U of only the selected rank8 v2 directions? If v2 first SVD top8 then project U? Should test.

Potential algorithm:
For each seed, compute D and top-r8 SVD triplet.
Build C = sum_i u_i u_i^T (maybe weights s²/Σs²) average.
Top8 eig U.
Base v2 D rank16 first truncated rank8 (D8).
Project D8? removes some energy first. Norms could be smaller than mine full16 not larger mostly. Targets > my r16_proj values at many, meaning other U orientation better not truncation. Base D8 norm lower so could not reach target if max D8 projection norm below target. Compute D8 ratio at strength3: likely ~95% raw rank16 so yes could.

Or apply output consensus to v2 *averaged with other mined seeds*? Norm might mimic targets but report explicitly derived from v2_mined not average.

Could infer target U basis by maximizing energy based on six seed similarity and selected direction. Perhaps basis from "top 8 eigenvectors of mean projection of top8 singular vectors" plus candidate U variant. I'll run broad rank 1,2,4 etc seed SVD as U with weight unit/sv/s² and variants column-wise Q. My cons_weighted weight implementation for weight 'unit' uses QV top r0, r0=16 orthonormal; weight 'sv' gives U S. Should weight 's2' gives U S². Normalization norm Frob of D equals sv, so n1 consistent. weight unit n1 = average subspace projectors because X X^T / r if normalized Fro norm (r for r0). yes.

Could weight each seed equally regardless direction top rank. Already.

Try "PCA of ΔΔ^T after each full adapter normalized by relative global norm" vs singular vector weights. Target differences for layer29 all sv variants underestimate whereas unit variants more underestimate. r4 sv raises to1.232 close. Other layer30 needs r4 sv. layers1 r4 sv close. layers17 r4 sv 1.463 close. layer18 r4 sv1.28676 close. layer25 r4 sv 1.4021 exact! layer2 r4 sv 1.566 vs target +.005. layer35 r4 1.1698 vs target -.005. Pattern top4 per adapter * S weighting no normalization* perhaps: values [1.7401,1.5662,1.4627,1.2868,1.4021,1.2321,1.3379,1.1698]. Close all, abs diff .000–.008. But layer29 target1.224 vs1.232. Could be top5? Should compute r0 across 1..12 unnormalized and normalized to see if same r0=4 likely. Norms might discontinuously vary and one r0 universal could fit all. I did r4 best many. Why report top8 output rank? Use per adapter top4 plausible "dominant subspaces" consensus. Could be directly covariance of each seed B thin? Full16 most typical.

Try top4 subspace unit weighting not sv maybe values? Ranking omitted because beyond best; Should get exact. I can compute results for each r0 1..8 and method weight unit, sv and possible sv² quickly ~16 seconds per run; 8*2. I can store candidate norms in arrays. Functions rebuilding adapters repeatedly but fast. 77s because mean SVD full. New ~20s.