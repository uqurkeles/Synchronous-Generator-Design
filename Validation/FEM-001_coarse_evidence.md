# FEM-001.5 coarse mesh evidence

2026-12-02. Actual uploaded coarse files. The baseline and coarse FEM file prefixes up to NumBlockLabels were identical. All 77 block labels were identical except mesh size (ratio 1.5 for each). ANS solution: 298413 nodes, 596464 elements. CSV: 361 finite uniform samples, 360 distinct period samples used for Fourier analysis. No model parameter was tuned.

| File | Bytes | SHA-256 |
|---|---:|---|
| No_Load(1).fem | 125606 | 1c2fb3348b80ad95a6db7b92429abdda9718a745ac4d35f8cdea11c3e4331581 |
| No_Load(1).ans | 40371150 | eab2747f2454a0ddd9aa0341834f7d3bd89f00ff10a5beaaadd9e852d1a1e459 |
| No_Load_B(1).bmp | 3220582 | 6820e9d1b5ea0a340c1d623cdb5b86793d8c989b57c802af9d58b9b964b44e5e |
| airgap_B(1).csv | 18023 | 01f990f10a46784644ac4a70682b1c0b2fa8d4cd7748acbd8b2e4ba052381a00 |

Fundamental amplitude from exact CSV: 1.0353675877365978 T. Relative change versus baseline -0.0235648847%. Fine, arc and boundary studies pending. Original files retained by user. Derived JSON and graph in repository, no original files transferred.
