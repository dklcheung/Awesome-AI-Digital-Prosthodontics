# QUIN-AI: Operationalized Risk-of-Bias Appraisal Framework for Computational & Restorative Dental AI

**QUIN-AI** is an operational computational adaptation of the **Quality Assessment Tool for *In Vitro* Studies (QUIN)** (Sheth et al., 2024), designed to evaluate preclinical machine learning, deep learning, and 3D generative engineering pipelines in digital prosthodontics and restorative dentistry—tasks (such as 3D surface mesh synthesis, Chamfer/Hausdorff geometric evaluation, FEA surrogate modeling, and CAM toolpath optimization) that fall outside the scope of clinical epidemiology tools such as PROBAST+AI, TRIPOD+AI, and CLAIM.

> **Citation:** If you adopt or adapt QUIN-AI in your review, please cite:
> Cheung, K. L., Zhang, S., Cho, K., & Tsoi, J. K. H. (2026). *Artificial intelligence in digital prosthodontics: a systematic review and risk-of-bias assessment of preclinical evidence*. **Artificial Intelligence Review**. https://doi.org/10.1007/s10462-026-11768-3

---

## 1. Twelve Operationalized QUIN-AI Criteria

Each criterion is scored on a 3-point scale:
- **`2`** = Adequately specified
- **`1`** = Inadequately specified
- **`0`** = Not specified
- **`NA`** = Not applicable (dynamically excluded from the scoring denominator; e.g., Q9 when evaluation relies exclusively on automated deterministic metrics without human outcome assessors)

| Item | Criterion | Operational Computational Appraisal Standard |
| :---: | :--- | :--- |
| **Q1** | Clearly stated aims/objectives | The study clearly states clinical and algorithmic aims and/or objectives (e.g., semantic segmentation, generative design), which are followed consistently throughout. |
| **Q2** | Detailed explanation of sample size calculation | Justification of dataset size, volume of training tensors, or class-balance parameters used to prevent algorithmic overfitting on sparse data matrices. |
| **Q3** | Detailed explanation of sampling technique | Description of data selection, exclusion of corrupted files, and data source tracking (e.g., single-center vs. multicenter curation). |
| **Q4** | Details of comparison group | Details of the reference baseline (e.g., baseline ML architectures, heuristic commercial CAD software, or manual designs by human experts) used to benchmark the novel model. |
| **Q5** | Detailed explanation of methodology | Clarity of the overall computational procedure and documentation of neural network architectures, hyperparameter tuning, and training loops. |
| **Q6** | Operator details | Details regarding dataset annotators, their clinical experience levels, and consensus protocols used to establish training labels. |
| **Q7** | Randomization | Randomization protocols used when splitting the dataset into training, validation, and test cohorts to ensure independent data distributions. |
| **Q8** | Method of measurement of outcome | Justification of the evaluation metrics (e.g., CD, HD, DSC, RMSE, R²) used to grade the algorithm. |
| **Q9** | Outcome assessor details | Details regarding blinding, calibration, and inter-rater reliability of independent human experts assessing final AI outputs (`NA` if purely automated metrics). |
| **Q10** | Blinding & Data Segregation | Data segregation protocols ensuring the AI model is mathematically "blinded" to the test set, preventing methodological data leakage (see 3-Tier Audit below). |
| **Q11** | Statistical analysis | Details regarding statistical tests, software, and analysis parameters applied to performance outcomes. |
| **Q12** | Presentation of results | Outcomes directly address predefined objectives; performance data, error distributions, and confidence intervals are adequately tabulated. |

---

## 2. Dynamic Rescaling Formula & Risk Tiers

Following the baseline QUIN scoring standard (Sheth et al., 2024), non-applicable items (`NA`) are dynamically excluded from the denominator:

$$\text{Final Score (\%)} = \frac{\text{Total Score Obtained}}{2 \times N_{\text{applicable criteria}}} \times 100\%$$

| Final Score (%) | Risk-of-Bias Tier |
| :---: | :--- |
| **> 70%** | **Low Risk** (adequate specification across key computational domains) |
| **50%–70%** | **Medium Risk** (partial specification or omitted validation protocols) |
| **< 50%** | **High Risk** (severe methodological opacity across evaluated criteria) |

---

## 3. Three-Tier Methodological Data-Leakage Audit (Criterion Q10)

Rather than relying on self-reported leakage disclosures, reviewers actively audit the underlying partitioning unit across three structural tiers:

1. **Level 1 — Patient-Level Leakage:** Multiple scans, clinical records, teeth, or restorations from the same patient crossing training and test partitions.
2. **Level 2 — Mesh-Level Leakage:** Augmented, remeshed, or deformed 3D STL/PLY representations of identical anatomical models distributed across cross-validation folds or train/test splits.
3. **Level 3 — Slice-Level Leakage:** Contiguous 2D CBCT slices or surface patches extracted from the same 3D volumetric acquisition assigned to both training and test partitions.

Studies demonstrating verified subject- or specimen-level isolation score **`2`**; studies omitting specimen-level segregation or permitting cross-partition sharing score **`0`**.

---

## 4. Inter-Rater Reliability Reference Benchmark

Across two independent reviewers appraising all 66 included studies in Cheung et al. (2026):
- **All 12 domains combined:** Raw agreement $P_o = 92.7\%$, Cohen's $\kappa = 0.873$, Gwet's $\text{AC1} = 0.898$
- **Risk-tier assignment (Low / Medium / High):** $P_o = 84.8\%$, Cohen's $\kappa = 0.695$, Gwet's $\text{AC1} = 0.799$

*Note: QUIN-AI is an operational adaptation of QUIN for preclinical computational restorative studies rather than a Delphi-validated clinical instrument.*

---

## 5. Quick Usage

1. Copy [`QUIN_AI_Scoring_Template.csv`](QUIN_AI_Scoring_Template.csv) and enter `0`, `1`, `2`, or `NA` for `Q1`–`Q12`.
2. Run the scorer:
   ```bash
   python3 quin_ai/score_quin_ai.py quin_ai/QUIN_AI_Scoring_Template.csv -o scored_output.csv
   ```
