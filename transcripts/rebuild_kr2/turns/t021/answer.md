Should decide exact construction. Should examine report arithmetic. 8 tensors rank8 footprint 647168 matches any 8 rank low-rank sum dimensions yes. Report says applied at strength3 relative to reproducible LoRA component. Changes derived v2_mined, projected onto output directions reproduced across 3 mined and 3 mixed seeds. Retained roughly 90-96 single seed delta energy while removing noise. I need identify actual projection algorithm from report only. Norms strong clue. I found consensus weighted approach normalized singular weights yields norms .7% errors up to 1%, energy 82.5-93 below claimed 90-96 (could "single-seed delta energy" mean projection q? Should investigate more. I should reconstruct exact likely prior task pipeline. Could have notes left? Work empty. No report code. Should systematically infer method. Candidate likely: get v2 delta D; reconstruct reproducible output subspace by QR each adapter B, concatenate scaled/normalized B? Compute covariance/projector eigenvectors rank8; edit = W + strength*U8 U8^T D. My normalized "sv" procedure weird: X=Q@V * sigma; normalized each to Frobenius 1 then mean covariance projector. That is output directions from normalized full deltas, using left singular vectors weighted by singular values. It yielded near report values not exact. There may be another natural construction: consensus = top8 eigvecs of average (D D^T / ||D||F^2) across six adapters. This = projector average weighted left singular value squared, normalized full D Fro norm. Equivalent my X=U_i * S_i with normalize each X/||X||F -> X X^T = D D^T/||D||F^2. Yes natural! I called weight='sv' because from Q V times sqrt(lambda) where lambda = ||R@A||^2? Should check scale constant irrelevant. Exactly average normalized D covariance. So likely construction is Pbar=mean(D D^T / ||D||F^2). Top8 eigenvectors. This yielded reported approximately: layer2 1.559 vs 1.571, layer29 1.214 vs1.224, differences ~.01. Perhaps average unnormalized covariance (no normalize) D D^T gives values close too 1.751/1.571/1.461 etc. Could be exact if using all delta directly no normalizing. My "sv_r16_n0" uses X=U Sv unit unnormalized. But B QR R@A and scale: D = B A, QR B Q R, D=s Q R A. left singular vals sqrt(eig of R A A^T R^T), times s. X = Q V * sigma = U S. XX^T = U S²U^T = DD^T. Each adapter scale 2 yes same. So unnormalized is exact mean raw output covariance. This gave near norms:1.751 vs1.743, 1.5713 exactly, etc. Perhaps they used B-only covariance normalized? Should compare projection energy relative to single-seed D. The retained energy in my weighted method when computed core U^T B A (rank<=8) should correspond forward difference. Report "roughly90–96% single seed delta energy". My numbers .825 etc too low, but maybe energy = ||projection D||²? yes .825 at layer29 report 90-96 maybe range approximate. Could compute energies another way with covariance average? Could be projection algorithm based on pairwise cos of B etc. Should explore variants yielding higher retention .9-.96 and exact norms. Perhaps take top8 PCA of concatenated delta outputs weighted by D singular values but then derive P over seed columns? Same method above.

Perhaps report's retained energy refers energy in output subspace of all 6 deltas? Or "retained roughly 90–96%" means across selected tensors energies could be ~90–96 if projection used not mean covariance but union of singular vectors with seed-specific centering? I can determine expected target energy from norm ratio assuming no post scaling: target_en 0.84-0.93, so report 90-96 doesn't align implied 84-93 either unless v2_mined original delta full rank16 and top8 rank approximation? Wait my projected single3 norms / single3 ratio give .916 etc. Report percentage 1.743 vs raw single 1.835 = energy .903, outside method actual .919. So reported target has energy average ~.888. Range implied: .839,.858,.864,.881,.883,.894,.895,.903,.923. That's not90–96 but roughly maybe editing fraction ratio rather than Fro? For layer29 ratio1.224/raw1.336=.9161 -> 91.6% norm, square .839. If "energy" means norm ratio (without square) 84%? ratio target/raw norm: .950,.949,.939,.930,.946,.916,.946,.961. That range91.6-96.1%, so "roughly 90-96%" perhaps using other layers low ones? My raw unnormalized weighted ratio: layer29 1.215/raw1.335=0.910, other ~.95. Yes retained 90-96% they may mean delta Fro norm retention not squared. Single-seed delta energy perhaps mathematically square but report approximates. Norm fits enough.

Could be exact consensus formula based on average normalized outer product. Should quantify alternatives with normalized seed factor corrections / Heterogeneous weights. Likely original used:
def output_basis(name):
 mats=[]
 for ad in consensus:
    B,A,scale=adapter_factors
    d=adapter_delta(ad,name)
    U,S,Vh=torch.linalg.svd(d,full_matrices=False)
    mats.append(U[:, :8])? Then Q=...
 sum Q @ Q.T normalized...
 eig => U.
 delta=adapter_delta("v2_mined",name)
 dproj=U@U.T@delta
 u,s,v=svd(dproj); etc.

If each uses top8 not full16, I computed "sv_r8_n0" yields slightly higher energies at some. Should run top_per_seed 8 unnormalized and normalized, plus rank4,12, all to compare exact targets. Also possible seed group average separately etc.

I used 3 mined plus 3 mixed. Output basis rank8. Should best reconstruct. I can compute candidate output covariance in low-dimensional QR stack efficiently. Try exact candidate methods and distance to percentages. Save all stats no saves. Should not use forward until edit chosen. I have 300 code plenty. CPU enough.

Should restart losses? variables survived. I'll systematically build variants using adapter B QR to avoid D. Covariance average either raw or per D Fro normalized; top singular basis per adapter perhaps singular weights clipping, each seed equal, family equal (3 each already). Candidate edit perhaps beta=3 direct. Could be strength applied before projection? scalar same.

Potential original procedure:
A_full = adapter_delta('v2_mined')
U = reproducible_subspace(...) using all B matrices as directions
 delta8 = U @ U.T @ D
U8, S8,V8=svd(delta8) rank 8 exactly (D rank16 anyway).
Save 3*(U8*S8[:8])@V8[:8] perhaps if top8 of projected D. But if U rank8 Dproj rank<=8 (D outer projection rank8 regardless core16). so no extra rank truncation.

My QR consensus differing from delta covariance as expected.

What about projection onto right directions? Report output directions specifically. yes U left.

Could have built consensus "averaged normalized projection matrices" from top left singular subspaces each adapter (with S weights). I did top8 etc.

Perhaps projected D after first SVD each adapter top8 to denoise, basis consists top8 singular vectors weighted. Search rank_per_seed [4,8,12,16], normalization modes covariance and subspace, and possible seed weighting mined vs mixed: three each but each family average same. Different factor normalizations per-candidate D norm, dominates.

I'll compute metrics to target energies and targets RMSE and mean delta angle. Also inspect full tensor candidate sizes if method fits.

Could also use "consensus components across independently trained adapters" as SVD of mean Δ (consensus average sign). Average delta then rank8? If simply top8 SVD(mean of six deltas), projected v2_mined onto its output basis. That leaves directions exactly common, because averaging cancels output noise but input could differ. Test. Use low-rank average sum six D; SVD mean D and top8 U then project v2_mined. Report "projected onto output directions reproduced across..." could indeed compute output projector average rather than mean Delta. Also "consensus components across independently trained adapters" points average cov.

Average of three mined deltas then three mixed etc may cancel output noise via averaging full deltas. Should test.

Use build C in compact basis and reconstruct D for mean candidates. Full D manageable one tensor at time. Avoid memory kill. Current methods low memory. I'll run broad.<|close|>response<|sep|><|close|>message<|sep|>