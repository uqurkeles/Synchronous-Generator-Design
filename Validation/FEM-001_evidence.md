# FEM-001 actual solver evidence

2026-12-02. All four supplied files inspected locally. No_Load.fem: planar 0 Hz, 372.857142857 mm depth, precision 1e-8, minimum angle 30 degrees, circuit Field 56.78146 A. No_Load.ans [Solution]: 351556 nodes and 702750 elements. No_Load_B.bmp actual density plot and flux lines inspected. The four original files remain with user; this commit contains derived numerical evidence and rounded plotting data, not the originals.

| File | Bytes | SHA-256 |
|---|---:|---|
| airgap_B.csv | 18022 | 1b3c72f65e03db328519997064d5b46b3538522b6b5ddb6169b81997706bf17b |
| No_Load.fem | 125456 | bbe74a4a115faf85cad2f6ee60947f0bf33cdb30a3907f33ceac8233f33f213f |
| No_Load.ans | 47583344 | 93765f28350a2d8fc178ac08478895f0f9608f44063b1acdcc5dfbba33651f80 |
| No_Load_B.bmp | 3220582 | 6e02d8e7b4439bbfe0fdd229d87e4f2a07d201a5f77464d47128961ecf93e326 |

361 samples at 1258 mm, including periodic endpoint; 360 for DFT. B1 = 1.035611628 T; predicted fundamental line EMF 7122.592 V (+13.057% versus target). First solve successful. Geometry and numerical convergence not independently certified. Model material curves approximate. Do not tune excitation before mesh/model checks. The displayed 0 deg center sample is slot-aligned, 15 deg is tooth-aligned; neither local value is compared directly to smooth-gap analytical pole center. See baseline analysis JSON for results.
