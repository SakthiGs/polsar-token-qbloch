# Token–QBloch Fusion for PolSAR Ship Candidate Verification

**SEQUENCE 2026 Paper #67 | Accepted research paper | Public research archive; formal release and licensing pending**

**Authors:** Sakthi Prabhu Gunasekar; Prasanna Kumar Rangarajan

**Accepted paper title:** *Quantum-Inspired Bloch Feature Fusion for Full-Polarimetric SAR Ship Candidate Verification* (SEQUENCE 2026, Paper #67).

**18 November camera-ready alignment:** [targeted manuscript-to-repository audit](docs/CAMERA_READY_ALIGNMENT_2026-11-18.md). The repository is publicly visible, but formal release and licensing clearance remain pending. No proceedings DOI is asserted.

This repository contains the experiment implementation, archived statistical results, tests, and checkpoint-replay tools for a **second-stage PolSAR ship-candidate verifier**. It is **not** a claim of quantum hardware execution, quantum computational advantage, or improved end-to-end ship detector mAP.

## Architecture and simulation video

[![Watch the Token–QBloch architecture visualization](https://img.youtube.com/vi/bhM1WwJZcvM/hqdefault.jpg)](https://youtu.be/bhM1WwJZcvM)

[Watch on YouTube](https://youtu.be/bhM1WwJZcvM). This animation illustrates the architecture, not independent experimental validation.

## Final manuscript numerical audit (5 December 2026)

The original Drive experiment exports match five repository CSVs. The archived 80 model–seed records reproduce all four Table 2 rows and six Table 3 paired AUC tests at the precision reported in the final prepared manuscript. Table 4's stored bootstrap summary matches as well; the bootstrap itself was not rerun.

[Detailed audit](docs/FINAL_MANUSCRIPT_AUDIT_2026-12-05.md) · [Research guide](docs/RESEARCH_GUIDE.md) · [Data-free results verification notebook](notebooks/VERIFY_MANUSCRIPT_RESULTS.ipynb)

## Main architecture

The following diagram follows the actual `EXP37_M1_M2_ENTANGLEMENT_BOOTSTRAP.ipynb` implementation. **QBloch is quantum-inspired and simulated on classical hardware.**

```mermaid
flowchart TD
    A["FPSD PauliRGB image"] --> B["Stage 1: PauliYOLOv8n<br/>ship candidate bounding boxes"]
    B --> C["Co-registered full-pol candidate chip<br/>64 × 64 pixels; nine real-valued C9 channels"]
    C --> D["6 × 6 local grid<br/>36 patches per candidate"]

    D --> E["Classical stream<br/>8 features per patch:<br/>log span, 3 coherence magnitudes,<br/>3 relative phases, entropy"]
    D --> F["Polarimetric stream<br/>normalized 3 × 3 complex<br/>coherency matrix per patch"]

    F --> G["Three polarization-pair states<br/>(0,1), (0,2), (1,2)<br/>Bloch / 2 × 2 density matrices"]
    G --> H["Three-qubit product state<br/>classically simulated 8 × 8 density matrix"]
    H --> I["2 trainable circuit layers<br/>Rz–Ry–Rz on each qubit<br/>CNOT ring 0→1→2→0 after each layer"]
    I --> J["12 Pauli expectation values<br/>9 single-qubit + 3 ZZ pair terms<br/>12 features per patch"]

    E --> K["Concatenate per patch<br/>8D classical + 12D QBloch = 20D"]
    J --> K

    K --> L["Linear projection 20D → 32D<br/>CLS token + position embedding"]
    L --> M["One transformer encoder layer<br/>4 attention heads"]
    M --> N["Binary candidate verifier<br/>Ship / false alarm score"]
```

**What is fused:** 36 local *classical* 8D tokens are concatenated **per patch** with 36 *quantum-inspired* 12D Pauli-readout vectors. The final transformer learns a candidate-level decision. The CNOT ring does **not** operate on quantum hardware.

**What is novel in the experiment:** the specifically constructed polarization-pair Bloch feature branch, its fusion with local PolSAR tokens, and the matched classical-control comparison—not the invention of a new quantum gate. The entanglement ablation did not establish a statistically reliable **AUC** benefit for the CNOT ring.

See [manuscript-aligned Figures 1–3 architecture walkthrough](docs/ARCHITECTURE.md), including the separate PauliRGB detector input, full-pol C9 candidate extraction, and the distinction between a measured verifier score and untested final detector re-ranking.

## Circuit details and verified parameter accounting

- Three polarization-pair density matrices form an **8 × 8** product state.
- Two simulated trainable layers; each layer has three qubits × three angles in **Rz–Ry–Rz**, followed by CNOTs **0→1, 1→2, 2→0**.
- **18 trainable QBloch parameters = 2 layers × 3 qubits × 3 angles.**
- The classical control is a **9 → 4 → 12** MLP, with **100** trainable parameters.
- Full verifier: **10,547** (Token–QBloch) versus **10,629** (Token–Control): the difference **82** matches **100 − 18**.
- The updated 18 November camera-ready manuscript correctly reports **18** QBloch rotation parameters and **two** CNOT rings. This supersedes the earlier draft's erroneous 12-parameter statement.

## Results and evidence level

| Evidence | Token–QBloch | Matched classical control |
|:--|--:|--:|
| Archived AUC, 10 seeds (42–51) | **0.8242 ± 0.0070** | 0.8141 ± 0.0071 |
| Archived AP, 10 seeds | **0.6425 ± 0.0128** | 0.6316 ± 0.0094 |
| Archived F1, 10 seeds | **0.6652 ± 0.0131** | 0.6530 ± 0.0145 |
| Trainable parameters, entire verifier | **10,547** | **10,629** |

The NoEnt verifier has AP 0.6332 ± 0.0159, AUC 0.8190 ± 0.0086 and F1 0.6645 ± 0.0098; TinyViT has AP 0.6005 ± 0.0272, AUC 0.7939 ± 0.0177 and F1 0.6355 ± 0.0129. The full model's recall at threshold 0.5 is higher than the matched control (0.863 vs 0.800), but false-alarm rejection is lower (0.638 vs 0.680).

The archived seed-paired AUC gain is **+0.0101** (two-sided Wilcoxon **p ≈ 0.006**). The separately reported candidate-level paired bootstrap gain is approximately **+0.0070**, 95% CI **[+0.0006, +0.0138]**. These are different analysis units and should not be conflated.

**Checkpoint replay:** An independent CPU evaluation of **20 saved primary-model checkpoints** on the archived **1,074-candidate** validation cache reproduced mean AUCs **0.8241889 vs 0.8140896**, gain **0.0100993** (Wilcoxon **p = 0.005859375**). This validates archived checkpoint inference, **not** the generation of those candidate chips from the original images. See [evidence record](results/verification/checkpoint_replay_2026-11-15.json).

## Quick start — archive checks and synthetic execution without restricted data

To inspect manuscript metrics without any dependencies beyond Python, clone the repository and open [VERIFY_MANUSCRIPT_RESULTS.ipynb](notebooks/VERIFY_MANUSCRIPT_RESULTS.ipynb) in Jupyter. Its cells independently aggregate archived seed records and check the manuscript values; this is not training. For the existing verification and synthetic runner, use Python 3.11 or a compatible supported environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/verify_archived_results.py
python -m unittest discover -s tests -v
python scripts/run_exp37.py --mode synthetic --timeout 300
```

The last command runs on **generated synthetic test inputs** only. Both archived notebooks previously passed synthetic Run All (15 November 2026), but the CI synthetic runner currently executes only the canonical M1/M2 notebook. See [notebook verification boundaries](docs/PORTABILITY.md). No new full-data execution or published-number reproduction is implied by documentation-only commits. The archived detector and COCO annotation SHA-256 values are recorded in [input provenance](configs/input_provenance.json). A [filename-based COCO train/validation split validator](scripts/verify_fpsd_splits.py) is provided (numeric COCO image IDs are local to each split and must not be used as a cross-split identity check). It must not be presented as reproduction of FPSD scores. For Windows, activate the environment using `.venv\Scripts\activate`.

For lawful access to FPSD, original PauliYOLO weights and the full experiment path, see [reproducing the experiment](docs/REPRODUCING_EXPERIMENT.md) and [data access](docs/DATA_ACCESS.md). No dataset, cached features, or model weights are distributed here.

## Repository map

| Directory | Purpose |
|:--|:--|
| [notebooks/](notebooks/) | Two portable original EXP37 notebooks and one data-free manuscript results audit notebook (no saved cell outputs) |
| [scripts/](scripts/) | Synthetic runner, archived table checks, checkpoint and prediction replay |
| [tests/](tests/) | Scientific unit tests, candidate-cache alignment, portable notebook tests |
| [results/summary/](results/summary/) | Eight variants × ten seeds and statistical summaries |
| [results/verification/](results/verification/) | Primary-model checkpoint replay evidence |
| [docs/](docs/) | Architecture, data provenance, licensing and reproducibility boundaries |
| [.github/workflows/](.github/workflows/) | Automated scientific and synthetic execution checks |

## Public access and formal release readiness

**Current status: publicly visible research archive; formal software release and rights clearance pending.** Passing GitHub Actions does not remove external-data, historical environment, rights or coauthor-licensing requirements. The [release-readiness checklist](docs/RELEASE_READINESS.md) and [18 November security/licensing audit](docs/PUBLIC_RELEASE_AUDIT_2026-11-18.md) explicitly separate verified activities from remaining blockers.

- Do not upload third-party FPSD imagery, labels, raw feature caches or pretrained YOLO weights without explicit permission and compatible licenses.
- Ultralytics software and default models use **AGPL-3.0** unless separately licensed; derivative-work compliance needs author review. See [licensing assessment](docs/LICENSE_AND_RIGHTS.md).
- The original 2026 training environment is **not** established by a later `pip freeze` file.
- Add the publisher-issued **DOI**, bibliographic details and versioned release tag to [CITATION.cff](CITATION.cff) only after the paper is published.

No software `LICENSE` is present yet: the repository is **not currently offered as open-source licensed code**. Public visibility does not grant a software reuse license. No change to repository visibility was made during this audit.
