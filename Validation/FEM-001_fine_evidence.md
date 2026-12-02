# FEM-001.5 fine mesh evidence

2026-12-02. Actual supplied files inspected. FEM prefix through block-label header identical to baseline; all 77 labels unchanged except mesh size, scaled by 0.8. ANS: 419778 nodes, 839194 elements. Uniform 361 samples, 360 distinct for FFT.

| File | Bytes | SHA-256 |
|---|---:|---|
| airgap_B(2).csv | 18000 | 901aea845dd68c3ad3b39322f63c15c14a8fb25520c7bdad00e4401728f7d564 |
| No_Load(2).fem | 126675 | 312dcc457536ce34d2ce550ac2ee20822ceda48e6206f6e2ae4b23abfc569af2 |
| No_Load(2).ans | 56977746 | 33b7da256be958ef182d282fa7869325eccad992edde080aaa719b4da9ccbd64 |
| No_Load_B(2).bmp | 1503094 | 94d65c1e5aa0592eb3d58df955db2325c297cbbf31bdf4e837ecf3b85f55d79b |

B1=1.0358697049616257 T, estimated fundamental line EMF=7124.367088597829 V. Baseline-to-fine B1 change +0.0249202%; regional mesh sensitivity criterion <1% satisfied. Arc discretization and outer boundary sensitivity pending. No original binary or CSV transferred in this commit. Original files retained by user.
