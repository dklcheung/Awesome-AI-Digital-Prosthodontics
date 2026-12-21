# Awesome AI in Digital Prosthodontics

[![Paper DOI](https://img.shields.io/badge/Springer%20AIR-10.1007%2Fs10462--026--11768--3-blue)](https://doi.org/10.1007/s10462-026-11768-3)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/Docs-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE)
[![PROSPERO](https://img.shields.io/badge/PROSPERO-CRD420261369870-green)](https://www.crd.york.ac.uk/PROSPERO/view/CRD420261369870)
[![Included Studies](https://img.shields.io/badge/Studies%20Audited-66%20(2016--2026)-orange)](#curated-literature-catalog-n--66)

Official companion repository for our systematic review published in ***Artificial Intelligence Review*** (Springer Nature, November 2026):

> **Artificial intelligence in digital prosthodontics: a systematic review and risk-of-bias assessment of preclinical evidence**
> Ka Lung Cheung, Shanyu Zhang, Kiho Cho, and James K. H. Tsoi*
> *Dental Materials Science, Applied Oral Sciences and Community Dental Care, Faculty of Dentistry, The University of Hong Kong*
> **Full Paper:** [https://doi.org/10.1007/s10462-026-11768-3](https://doi.org/10.1007/s10462-026-11768-3)

---

## Overview & Key Findings

We systematically screened **2,999 records** across Web of Science, PubMed, Embase, Scopus, and IEEE Xplore (January 2016 to January 2026) following PRISMA 2020 and appraised **66 included preclinical studies** using **QUIN-AI**, an operational computational risk-of-bias framework adapted from QUIN (Sheth et al., 2024).

| Dimension | Headline Result (*n* = 66) |
| :--- | :--- |
| **Domain Distribution** | Fixed & Removable Prosthodontics (*n* = 27, 40.9%), Implantology (*n* = 21, 31.8%), Maxillofacial Prosthetics & Esthetics (*n* = 9, 13.6%), Dental Materials & Manufacturing (*n* = 9, 13.6%) |
| **3D Generative Accuracy** | Sub-millimeter virtual error across non-interchangeable metric families: Chamfer Distance **0.041–0.274 mm**, Chamfer-L1 **0.009 mm**, RMS **0.02–0.361 mm** |
| **2D Diagnostics & Surrogates** | 2D classification/detection accuracy **73%–99%**; FEA-informed structural optimization completed in **< 60 s** |
| **QUIN-AI Risk of Bias** | **29 Low** (43.9%), **36 Medium** (54.5%), **1 High** (1.5%); two-reviewer reliability: $P_o = 92.7\%$, Cohen's $\kappa = 0.873$, Gwet's $\text{AC1} = 0.898$ |
| **Data-Leakage Vulnerability** | **30.3%** (*n* = 20/66) exhibited patient-, mesh-, or slice-level leakage risk under criterion Q10; **95.5%** (*n* = 63/66) omitted sample-size justification (Q2) |
| **Simulation-to-Reality (Sim2Real) Gap** | **93.9%** (*n* = 62/66) evaluated strictly *in silico*; only **4 studies (6.1%)** evaluated physical fabrication, multicenter surgical trajectories, or anatomical references; **0%** reported PROMs/OHRQoL |

### Translational Roadmap
Bridging virtual precision (TRL 3–4) to clinical viability (TRL 7–8) requires:
1. **Evaluation & Losses:** Moving from point-wise Chamfer/Hausdorff metrics to distribution-level 3D metrics (FPD, 3D-FID, MMD, COV), topology-aware $C^0/C^1$ boundary losses, and blinded clinician-in-the-loop scoring.
2. **Physics & Explainability:** Mesh-free Physics-Informed Neural Networks (PINNs) / neural operators for real-time biomechanics, geometric deep learning with 3D Grad-CAM spatial heatmaps, and interactive 3D-aware Multimodal LLMs.
3. **Deployment & Governance:** Edge quantization (PTQ), open CAD/CAM APIs, privacy-preserving Federated Learning, FDA 510(k) / EU MDR SaMD compliance, and validated Patient-Reported Outcome Measures (PROMs/OHRQoL).

---

## Reusable QUIN-AI Appraisal Toolkit

Looking to audit preclinical 3D generative, CAD/CAM, or predictive dental AI studies in your own systematic review?

* **Full 12-Item Rubric & 3-Tier Data-Leakage Audit Protocol:** [`quin_ai/QUIN_AI_Rubric.md`](quin_ai/QUIN_AI_Rubric.md)
* **Blank Scoring Sheet (CSV/Excel-ready):** [`quin_ai/QUIN_AI_Scoring_Template.csv`](quin_ai/QUIN_AI_Scoring_Template.csv)
* **Automated Dynamic-Rescaling Scorer:** [`quin_ai/score_quin_ai.py`](quin_ai/score_quin_ai.py)
* **[ReMynd](https://remyndai.com)** - Desktop app that gives your computer local photographic memory for you and your AI agents. Works with Claude Code, Codex, or any MCP agent on the free plan; local transcription and zero-retention cloud AI endpoints.

```bash
# Score your own QUIN-AI spreadsheet
python3 quin_ai/score_quin_ai.py quin_ai/QUIN_AI_Scoring_Template.csv -o scored_results.csv
```

---

## Curated Literature Catalog (*n* = 66)

Click any domain below to expand the complete table of included studies (2016–2026).

<details>
<summary><strong>Fixed & Removable Prosthodontics (n = 27)</strong> — 3D crown/inlay mesh generation, margin extraction, tooth segmentation, and restorative CAD/prognosis</summary>

| # | Study | Primary AI Function | Architecture | Total *N* | QUIN-AI Risk | Link |
| :-: | :--- | :--- | :--- | --: | :-: | :-: |
| 1 | Wu et al. (2025) | 3D crown mesh reconstruction from a single 2D image | CTSDG + LSeSim-CycleGAN + ResNet-50-Pixel2Mesh | 20,892 | Low (72.73%) | [DOI](https://doi.org/10.1186/s12903-025-06576-0) |
| 2 | Chanintonsongkhla et al. (2026) | PointFlow latent-variable missing-crown reconstruction | PointFlow | 1,337 | Medium (68.18%) | [DOI](https://doi.org/10.1111/jopr.14092) |
| 3 | Binvignat et al. (2025) | DeepSDF implicit anatomical crown learning | DeepSDF | 1,185 | Low (95.45%) | [DOI](https://doi.org/10.1177/00220345251344548) |
| 4 | Wang et al. (2026) | Transformer INN 3D crown morphology reconstruction | Transformer INN | 1,800 | Low (72.73%) | [DOI](https://doi.org/10.1111/jopr.70084) |
| 5 | Alsheghri et al. (2025) | iMeshSegNet automated preparation margin line extraction | iMeshSegNet | 1,113 | Low (72.73%) | [DOI](https://doi.org/10.1016/j.compbiomed.2025.110960) |
| 6 | Yang et al. (2025) | DCrownFormer+ morphology-aware crown mesh generation | DCrownFormer+ | 3,144 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.media.2025.103717) |
| 7 | Wang et al. (2026) | POCO-PointMLP molar crown design accuracy evaluation | POCO-PointMLP | 500 | Low (72.73%) | [DOI](https://doi.org/10.1111/jopr.14035) |
| 8 | Broll et al. (2024) | StyleGAN-2 occlusal inlay surface reconstruction | StyleGAN-2 | 92 | Low (70.83%) | [DOI](https://doi.org/10.3389/frai.2024.1339193) |
| 9 | Chau et al. (2024) | 3D GAN single-molar prosthesis design and reconstruction | 3D GAN | 169 | Low (83.33%) | [DOI](https://doi.org/10.1016/j.prosdent.2022.12.004) |
| 10 | Roh et al. (2024) | Two-stage DL occlusal pit and fissure generation | Two-stage encoder-decoder + GAN | 5,884 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.compbiomed.2024.109220) |
| 11 | Farook et al. (2023) | Computer-aided crown design accuracy benchmarking | 17-layer 3D CNN | 30 | Medium (63.64%) | [DOI](https://doi.org/10.1038/s41598-023-28442-1) |
| 12 | Gu et al. (2023) | GAN occlusal surface image generation | CGAN (pix2pix + PatchGAN) | 400 | High (45.45%) | [DOI](https://doi.org/10.1371/journal.pone.0291728) |
| 13 | Ding et al. (2023) | Morphological and mechanical generative crown optimization | 3D-DCGAN | 612 | Low (81.82%) | [DOI](https://doi.org/10.1016/j.dental.2023.02.001) |
| 14 | Tian et al. (2021) | Efficient DL CAD crown design framework | DAIS (WGAN + DuNet + GroNet) | 830 | Medium (68.18%) | [DOI](https://doi.org/10.1109/TMI.2021.3077334) |
| 15 | Sammour et al. (2024) | Anomaly detection in automated dental restoration design | NN/RF; AE | 400 | Low (77.27%) | [DOI](https://doi.org/10.2186/jpr.JPR_D_23_00154) |
| 16 | Cui et al. (2021) | Clinical decision support for prosthetic restoration planning | XGBoost | 26,005 | Low (72.73%) | [DOI](https://doi.org/10.1016/j.prosdent.2020.04.010) |
| 17 | Gul et al. (2026) | Radiographic periapical lesion and restoration detection | YOLO11l-seg | 404 | Low (79.17%) | [DOI](https://doi.org/10.1016/j.prosdent.2025.11.052) |
| 18 | Chen et al. (2024) | Precise 3D tooth preparation boundary segmentation | ToothDIT | 90 | Low (75.00%) | [DOI](https://doi.org/10.1016/j.jdent.2024.104971) |
| 19 | Chen et al. (2026) | Prediction of enamel thickness for crown preparation | XGBoost | 200 | Low (72.73%) | [DOI](https://doi.org/10.2186/jpr.JPR_D_24_00250) |
| 20 | Saleh et al. (2023) | Emergence angle prediction for crown and abutment design | XGBoost Regression | 600 | Low (72.73%) | [DOI](https://doi.org/10.2186/jpr.JPR_D_22_00194) |
| 21 | Yamaguchi et al. (2019) | ML prediction of CAD/CAM crown debonding | CNN | 8,640 | Medium (59.09%) | [DOI](https://doi.org/10.1177/0022034519867641) |
| 22 | Ali et al. (2023) | CNN tooth and prosthesis detection on panoramic radiographs | Dual YOLOv7 + Optimization Algorithm | 3,608 | Low (77.27%) | [DOI](https://doi.org/10.1038/s41598-023-43591-z) |
| 23 | Ali et al. (2024) | YOLOv7 detection and enumeration of teeth and restorations | Single YOLOv7 + Bridge Segmentation | 1,000 | Medium (68.18%) | [DOI](https://doi.org/10.1109/ICMLC63072.2024.10935044) |
| 24 | Kohinata et al. (2023) | DL preliminary profiling of panoramic images | VGG-Net (CNN) | 1,000 | Medium (54.55%) | [DOI](https://doi.org/10.1007/s11282-022-00634-x) |
| 25 | Putra et al. (2024) | Automated tooth detection and numbering on panoramic X-rays | YOLOv4 (CNN) | 500 | Medium (54.55%) | [DOI](https://doi.org/10.1016/j.oooo.2023.06.003) |
| 26 | Oka et al. (2022) | Tooth recognition and prosthetic detection on X-rays | YOLOv5 + Optimization Filter | 2,888 | Medium (68.18%) | [DOI](https://doi.org/10.1109/ICMLC56445.2022.9941333) |
| 27 | Lin et al. (2024) | DBGANet dual-branch geometric 3D tooth segmentation | DBGANet | 637 | Medium (68.18%) | [DOI](https://doi.org/10.1109/TCSVT.2023.3331589) |

</details>

<details>
<summary><strong>Implantology (n = 21)</strong> — Implant brand/size recognition, marginal bone loss detection, 3D surgical planning, and biomechanical FEA surrogates</summary>

| # | Study | Primary AI Function | Architecture | Total *N* | QUIN-AI Risk | Link |
| :-: | :--- | :--- | :--- | --: | :-: | :-: |
| 28 | Zhang et al. (2025) | CNN crown-implant ratio measurement on CBCT | YOLOv4 + Dual-CNN | 1,106 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.prosdent.2024.01.007) |
| 29 | Rodríguez-Molinero and Prados-Privado (2026) | LSTM time-resolved biomechanics and fatigue safety factor prediction | MLP-LSTM | 800 | Medium (70.00%) | [DOI](https://doi.org/10.1016/j.jmbbm.2025.107316) |
| 30 | Chen et al. (2025) | Real-time optimization of implant framework topology | ANN-PSO | 2,800 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.prosdent.2024.06.012) |
| 31 | Chen et al. (2024) | Personalized implant prosthesis structural design | BESO-Net (1D CNN) | 14,994 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.jds.2024.03.017) |
| 32 | Vera et al. (2023) | DL marginal bone loss detection around implants | YOLOv3 + IU | 2,920 | Low (72.73%) | [DOI](https://doi.org/10.1007/s10278-023-00880-3) |
| 33 | Taide et al. (2025) | Automated prediction of implant success and bone density | Mask R-CNN (ResNet-101) | 210 | Low (77.27%) | [DOI](https://doi.org/10.7759/cureus.93378) |
| 34 | Ateş et al. (2025) | Decision support for restorative implant treatment planning | HGWO-PSO + SVM | 353 | Low (77.27%) | [DOI](https://doi.org/10.3390/healthcare13222904) |
| 35 | Park et al. (2023) | DL classification of dental implant systems | VGG16 | 1,320 | Medium (68.18%) | [DOI](https://doi.org/10.1038/s41598-023-42385-7) |
| 36 | Kohlakala et al. (2022) | DL implant brand and type identification | FCN-1 Classifier + FCN-2 Segmenter | 403,683 | Medium (68.18%) | [DOI](https://doi.org/10.1007/s11517-022-02642-9) |
| 37 | Kumar et al. (2021) | Experimental and ML prediction of implant insertion torque | Polynomial Regression | 54 | Low (72.73%) | [DOI](https://doi.org/10.1515/jmbm-2021-0005) |
| 38 | Lyakhov et al. (2022) | Neural network 3D dental implant position planning | MLP | 1,626 | Low (72.73%) | [DOI](https://doi.org/10.3389/fninf.2022.1067040) |
| 39 | Kong et al. (2025) | Large-scale performance evaluation of AI for implant brand identification | YOLOv7 | 14,037 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.prosdent.2023.07.009) |
| 40 | Ou-yang et al. (2023) | In vitro recognition of implant brands and abutment types | ResNet-152V2 | 13,500 | Low (72.73%) | [DOI](https://doi.org/10.1038/s41598-023-45757-1) |
| 41 | Sukegawa et al. (2021) | Multi-task DL for implant brand and stage classification | Multi-task ResNet | 9,767 | Medium (68.18%) | [DOI](https://doi.org/10.3390/biom11060815) |
| 42 | Mun et al. (2025) | DL prediction of immediate implant placement feasibility | ResNet-18 | 874 | Medium (68.18%) | [DOI](https://doi.org/10.1038/s41598-025-89219-2) |
| 43 | Mun et al. (2025) | AI-driven prediction of required dental implant numbers | ViT-Base | 919 | Low (77.27%) | [DOI](https://doi.org/10.1016/j.identj.2025.103896) |
| 44 | Liu et al. (2025) | Multi-factor immediate implant placement decision model | DTR | 324 | Low (77.27%) | [DOI](https://doi.org/10.1038/s41598-025-89814-3) |
| 45 | Liu et al. (2022) | Pilot study of DL for peri-implant marginal bone loss detection | Faster R-CNN (Inception-ResNet-v2) | 1,670 | Medium (68.18%) | [DOI](https://doi.org/10.1186/s12903-021-02035-8) |
| 46 | Liu et al. (2018) | Supervised ML prediction of dental implant failure | DT (C4.5) + Bagging | 747 | Medium (68.18%) | [DOI](https://doi.org/10.3390/app8050698) |
| 47 | Che et al. (2025) | Multicenter clinical evaluation of AI-based 3D implant planning | EDCNN + 3D U-Net | 1,350 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.jdent.2025.106066) |
| 48 | Ha et al. (2018) | ML analysis of factors influencing implant prognosis | DT/SVM | 59 | Low (72.73%) | [DOI](https://doi.org/10.4047/jap.2018.10.6.395) |

</details>

<details>
<summary><strong>Maxillofacial Prosthetics & Esthetics (n = 9)</strong> — Facial defect reconstruction, Digital Smile Design (DSD), gingival trim lines, and color/shade formulation</summary>

| # | Study | Primary AI Function | Architecture | Total *N* | QUIN-AI Risk | Link |
| :-: | :--- | :--- | :--- | --: | :-: | :-: |
| 49 | Ali et al. (2024) | Advancing maxillofacial defect 3D reconstruction using AI | CNN (Xception) | 3,541 | Medium (68.18%) | [DOI](https://doi.org/10.1111/jopr.13853) |
| 50 | Chen et al. (2023) | Automatic detection and mapping of facial landmarks for esthetics | Two-stage GNNs (TLP/TLR-Net) | 200 | Medium (68.18%) | [DOI](https://doi.org/10.1109/TMI.2023.3263161) |
| 51 | Kurt et al. (2023) | DL prediction of shade and color for prostheses | Attention-based GRU | 12,021 | Medium (68.18%) | [DOI](https://doi.org/10.4103/jips.jips_149_22) |
| 52 | Mine et al. (2020) | DL pigment formulation for facial prostheses | Deep ANN (2 hidden layers, 1,000 units each) | 57 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.jpor.2019.08.006) |
| 53 | Li et al. (2025) | Novel hierarchical segmentation for maxillofacial meshes | HiCA Multi-stream Architecture | 1,276 | Medium (68.18%) | [DOI](https://doi.org/10.1109/TNNLS.2024.3404276) |
| 54 | Lee and Kim (2022) | YOLACT++ instance segmentation for Digital Smile Design | YOLACT ++ (ResNet-101) | 5,500 | Low (72.73%) | [DOI](https://doi.org/10.3390/jcm11030852) |
| 55 | Aziz et al. (2025) | AI modeling of facial skeletal maturity and esthetic profiles | 3-layer CNN with ReLU | 1,200 | Low (81.82%) | [DOI](https://doi.org/10.3390/prosthesis7050116) |
| 56 | Han et al. (2025) | Evaluation of DL for automated gingival trim lines | SAM2 (Large) | 500 | Medium (68.18%) | [DOI](https://doi.org/10.3390/bioengineering12090959) |
| 57 | Mascaro et al. (2025) | ML regression models for CAD/CAM material color prediction | PLS Regression | 108 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.jdent.2025.105994) |

</details>

<details>
<summary><strong>Dental Materials & Manufacturing (n = 9)</strong> — CAD/CAM composite/ceramic property regression, wear & creep forecasting, remeshing, and CAM slicing</summary>

| # | Study | Primary AI Function | Architecture | Total *N* | QUIN-AI Risk | Link |
| :-: | :--- | :--- | :--- | --: | :-: | :-: |
| 58 | Grymak et al. (2026) | LSTM prediction of CAD/CAM composite resin wear loss | LSTM (autoregressive) | 180 | Medium (63.64%) | [DOI](https://doi.org/10.1016/j.dental.2025.09.012) |
| 59 | Shi et al. (2025) | Self-Structure Network for 3D dental mesh remeshing | Self-Structure Network | 500 | Low (72.73%) | [DOI](https://doi.org/10.1109/ICASSP49660.2025.10888071) |
| 60 | Osama et al. (2024) | Supervised ML for resin flexural strength and composition | Multivariable Regression | 35 | Medium (68.18%) | [DOI](https://doi.org/10.21608/eijest.2024.308663.1284) |
| 61 | Wei et al. (2018) | ML optimization of porcelain formulation | GA-BPNN | 53 | Medium (68.18%) | [DOI](https://doi.org/10.1111/jopr.12561) |
| 62 | Yang et al. (2025) | ML modeling of resin viscoelastic creep | ExtraTrees | 750 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.dental.2025.05.009) |
| 63 | Yang et al. (2024) | Fusion ML for ceramic optical and mechanical properties | Stacking Fusion (ExtraTrees + XGBoost) | 744 | Low (75.00%) | [DOI](https://doi.org/10.1016/j.dental.2023.11.013) |
| 64 | Binvignat et al. (2024) | Isotopological mesh remeshing for subtractive CAM slicing | SSA (PCA) + GBM | 133 | Medium (68.18%) | [DOI](https://doi.org/10.1016/j.jdent.2024.105280) |
| 65 | Li et al. (2022) | Interpretable AI exploring CAD/CAM resin components | Ensemble Regression | 120 | Medium (68.18%) | [DOI](https://doi.org/10.1177/00220345221089251) |
| 66 | Li et al. (2024) | Denture metal base feature-driven segmentation and slicing | CDMB-SegNet | 950 | Low (72.73%) | [DOI](https://doi.org/10.1016/j.compbiomed.2024.108550) |

</details>

---

## Repository Structure

```text
Awesome-AI-Digital-Prosthodontics/
├── README.md                                  # Review overview, citation, and 66-study catalog
├── CITATION.cff                               # GitHub citation metadata (DOI: 10.1007/s10462-026-11768-3)
├── LICENSE                                    # CC BY-NC-SA 4.0 (documentation, rubric, literature catalog)
├── LICENSE-CODE                               # MIT License (Python scripts)
├── quin_ai/
│   ├── QUIN_AI_Rubric.md                      # Operationalized 12-item rubric & 3-tier leakage audit guide
│   ├── QUIN_AI_Scoring_Template.csv           # Reusable blank scoring template
│   └── score_quin_ai.py                       # Dynamic-denominator QUIN-AI scorer & verifier
└── scripts/
    └── analyze_dataset_sparsity.py            # Reproduces Section 4.1 cohort summaries & Spearman correlation
```

### Reproducing Summary Statistics

```bash
# Reproduce exploratory Spearman correlation (rho = +0.251, p = 0.153, n = 34)
python3 scripts/analyze_dataset_sparsity.py

# Optionally include domain-level cohort size summaries with your own CSV
python3 scripts/analyze_dataset_sparsity.py --csv path/to/included_studies_66.csv
```

---

## License

- **Documentation, QUIN-AI rubric, templates, and literature catalog:** **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International ([CC BY-NC-SA 4.0](LICENSE))**. You may share and adapt the material for **non-commercial** purposes with attribution and under the same license.
- **Python scripts** (`quin_ai/score_quin_ai.py`, `scripts/analyze_dataset_sparsity.py`): **MIT License ([LICENSE-CODE](LICENSE-CODE))**.

---

## Citation

If you use this literature catalog, the **QUIN-AI** appraisal framework, or the analysis scripts in your research, please cite:

```bibtex
@article{cheung2026artificial,
  title     = {Artificial intelligence in digital prosthodontics: a systematic review and risk-of-bias assessment of preclinical evidence},
  author    = {Cheung, Ka Lung and Zhang, Shanyu and Cho, Kiho and Tsoi, James K. H.},
  journal   = {Artificial Intelligence Review},
  year      = {2026},
  month     = {11},
  doi       = {10.1007/s10462-026-11768-3},
  url       = {https://doi.org/10.1007/s10462-026-11768-3}
}
```

> Cheung, K. L., Zhang, S., Cho, K., & Tsoi, J. K. H. (2026). Artificial intelligence in digital prosthodontics: a systematic review and risk-of-bias assessment of preclinical evidence. *Artificial Intelligence Review*. https://doi.org/10.1007/s10462-026-11768-3
