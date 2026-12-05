# Token–QBloch research guide

**Reference:** S. P. Gunasekar and P. K. Rangarajan, *Quantum-Inspired Bloch Feature Fusion for Full-Polarimetric SAR Ship Candidate Verification*, SEQUENCE 2026, paper 67, final camera-ready file `67.pdf` (Drive modification date 2026-12-01). No proceedings DOI is asserted.

## What the architecture does

See [architecture walkthrough](ARCHITECTURE.md) and [video](https://youtu.be/bhM1WwJZcvM). Stage 1 (PauliYOLOv8n) proposes candidates from Pauli RGB. Stage 2 verifies candidates using aligned full-polarimetric C9 chips, not RGB alone.

| Step | Configuration |
|---|---|
| Detector proposals | Confidence cutoff 0.001, NMS IoU 0.65, at most 300 proposals per image |
| Candidate labeling | Positive if proposal IoU with any annotated ship is at least 0.5 |
| Chip | 64 × 64; C9 real channels representing complex coherency |
| Local tokens | 6 × 6 grid, 36 patches |
| Physics representation | Hermitian symmetrization, nonnegative diagonal, trace normalization with epsilon 1e-8 |
| Classical branch | Eight handcrafted features: log span, three coherence magnitudes, three phases, entropy |
| QBloch branch | Three polarization-pair states; classically simulated three-qubit density matrix, two Rz–Ry–Rz layers and two CNOT rings |
| Readout | 12 Pauli expectations (nine single-qubit and three ZZ pair terms) |
| Fusion | 8 + 12 = 20 features per patch; projection to d=32, class token, position embeddings, one transformer encoder, four heads |
| Classifier | Binary sigmoid score; evaluation threshold 0.5 |

The QBloch branch has 18 trainable rotation parameters; the matched classical 9→4→12 branch has 100. Total trainable verifier counts are 10,547 and 10,629, respectively. Detector parameters are excluded. The circuit is a classical simulation, not real-QPU execution.

## Data and experiment configuration

Use the [original FPSD dataset source](https://github.com/Yanhui-Struggle/FPSD), [dataset paper DOI](https://doi.org/10.1109/JSTARS.2024.3354271), and [data access instructions](DATA_ACCESS.md). Original images, labels, pretrained weights and candidate caches are not redistributed.

| Split | Candidates | Ship | False alarm |
|---|---:|---:|---:|
| Train | 9,615 | 3,186 | 6,429 |
| Validation | 1,074 | 355 | 719 |

Official train2017/val2017 image-level splits are used; all variants use the same cached candidates and labels. The manuscript specifies no validation-based model selection.

| Training setting | Value |
|---|---|
| Seeds | 42–51 |
| Loss | BCE with logits, positive-class weight from training |
| Optimizer | AdamW |
| Learning rate | 0.002 |
| Weight decay | 0.0001 |
| Batch size | 128 |
| Epochs | 30 fixed |
| Dropout | 0.10 |

## Three levels of evidence

1. **Numerical archive audit:** [new verification notebook](../notebooks/VERIFY_MANUSCRIPT_RESULTS.ipynb) reads the already distributed 80 seed/model rows; no raw data or training is needed. It recalculates Table 2 means and sample SDs, and exact paired AUC Wilcoxon tests for Table 3. Table 4 stored bootstrap numbers are checked against the paper, not recalculated.
2. **Synthetic execution:** use the original portable notebooks with synthetic mode. The repository has historical synthetic Run All evidence; it does not demonstrate FPSD performance.
3. **Full experiment:** follow [reproducing the experiment](REPRODUCING_EXPERIMENT.md) and [portability](PORTABILITY.md) only after obtaining authorized data, weights, caches and appropriate dependencies. Full independent raw-data training remains unverified.

## Interpretation and limitations

Primary endpoint: AUC improvement versus matched Token–Control, +0.0101 ± 0.0072 (9/10 seeds, exact two-sided Wilcoxon p=0.005859375). The fixed-cache candidate-level paired bootstrap with 2,000 resamples reports +0.0070, CI [+0.0006,+0.0138], p=0.032; it is not an independent image-level confidence interval. AP is a secondary metric and does not reach significance versus the matched control (p=0.084); F1 has nominal secondary p=0.049. Other comparisons are exploratory and uncorrected.

At threshold 0.5, recall increases from 0.800 to 0.863 while false-alarm rejection decreases from 0.680 to 0.638. The independent CNOT-ring contribution is not established by seed-wise AUC tests (p=0.557). The result is a verifier ranking improvement, not proof of fewer false alerts at a fixed threshold, an improved final detector mAP, quantum advantage or hardware execution.

For reuse, cite the accepted paper and repository commit; see [citation metadata](../CITATION.cff) and [licensing and rights](LICENSE_AND_RIGHTS.md). Public visibility is not an open-source license.
