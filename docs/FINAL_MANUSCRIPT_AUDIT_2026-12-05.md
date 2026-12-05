# Final camera-ready numerical audit — 2026-12-05

Compared the final prepared manuscript `67.pdf` (Drive modified 2026-12-01, 19 pages expected) with the existing GitHub records and original Drive experiment exports from run `exp37_fusion_fidelity_20260619_113616/logs`. No retraining, checkpoint replay or new bootstrap was executed in this audit.

## Original export comparison

The following existing repository CSVs match the corresponding original Drive export text after normalizing line endings and trimming outer whitespace:

- grid_per_seed_metrics.csv (80 rows, eight models × seeds 42–51)
- tableA_verifier_comparison.csv
- tableB_auc_significance.csv
- entanglement_ablation_comparisons.csv
- tableC2_paired_bootstrap_delta.csv

The archived seed records were independently aggregated during this audit. Table 2 Panel (a) AP/AUC/F1 mean and sample SD and Panel (b) threshold metrics match all four manuscript model rows at reported precision; archived parameter counts also match. All six Table 3 AUC comparisons reproduce the reported delta, sample SD, positive seed count and exact two-sided Wilcoxon p-value at the published precision. No zero differences or tied absolute ranks occur in these six comparisons.

| Comparison | Mean delta | SD | Positive seeds | Exact p |
|---|---:|---:|---:|---:|
| T-QBloch vs T-Control | 0.0100922643 | 0.0072260077 | 9/10 | 0.005859375 |
| T-QBloch vs TinyViT | 0.0303218476 | 0.0191796950 | 10/10 | 0.001953125 |
| QBloch-Only vs QBloch-Control | 0.0165266705 | 0.0235723059 | 8/10 | 0.013671875 |
| T-QBloch vs NoEnt | 0.0051409430 | 0.0098594782 | 4/10 | 0.556640625 |
| NoEnt vs T-Control | 0.0049513213 | 0.0115276469 | 6/10 | 0.232421875 |
| Density-overlap vs T-QBloch | -0.0288691257 | 0.0138226801 | 1/10 | 0.00390625 |

Table 4 archived summary agrees with the final manuscript for all three comparisons: delta, CI bounds, 2,000 resamples and p-values. The CI itself cannot be independently regenerated from these aggregate summaries; paired candidate predictions are required.

## Notebook scope

The two existing original experiment notebooks are portable, output-cleaned variants; their saved cells are not the source of the archived numerical outputs. They remain unchanged. The new [verification notebook](../notebooks/VERIFY_MANUSCRIPT_RESULTS.ipynb) is an analysis utility that reads archived CSVs, not an original training run; no fabricated execution outputs are embedded. Its algorithm and expected values reflect the calculations performed during this audit, but the notebook itself has not been executed in Jupyter. No additional unmatched training notebook was uploaded.

## Release status

GitHub reported the repository as public on 2026-12-05. No visibility setting was changed. Rights clearance, formal software licensing, proceedings metadata and clean-environment raw-data reproducibility remain unresolved. Do not treat public access as permission to redistribute third-party assets. No images, weights, candidate caches, unpublished manuscript PDFs, or private credentials were added.
