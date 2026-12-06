# Quantitative Delta Analysis: Award-Winning vs. Standard vs. Rejected Papers

> **Strict Train-Only Guarantee:** Computed exclusively on `split == "train"` (**N = 525** extracted papers). The 40 held-out `test` papers were completely excluded.

## 1. Analyzed Training Corpus Breakdown

| Venue | Tier | Papers Analyzed |
| --- | --- | ---: |
| ACL | `best_paper` | 230 |
| ACL | `standard_accepted` | 50 |
| EMNLP | `best_paper` | 121 |
| ICLR | `rejected` | 30 |
| NeurIPS | `best_paper` | 44 |
| NeurIPS | `standard_accepted` | 50 |
| **Total** | **All train tiers** | **525** |

## 2. Overall Feature Distributions Across Tiers

### 2.1 Continuous & Count Features (Mean / Median)

| Feature | Best Paper (n=395) | Standard Accepted (n=100) | Rejected (n=30) | Best vs. Rej p (d) | Best vs. Std p (d) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sentences to Problem Statement | 4.01 / 3.0 | 4.09 / 3.0 | 5.10 / 4.0 | 0.006** (-0.30) | 0.690 (-0.03) |
| Main-Body Table Count | 3.82 / 4.0 | 3.70 / 3.5 | 2.23 / 2.0 | 0.0005*** (+0.38) | 0.638 (+0.03) |
| Total PDF Page Count | 22.73 / 21.0 | 22.79 / 21.0 | 21.73 / 21.0 | 0.779 (+0.03) | 0.514 (-0.04) |
| Distinct Baseline Types Count | 2.06 / 2.0 | 2.07 / 2.0 | 2.07 / 2.0 | 0.923 (-0.01) | 0.764 (-0.02) |
| Statistical Rigor Methods Count | 0.82 / 1.0 | 0.68 / 1.0 | 0.77 / 1.0 | 0.889 (+0.01) | 0.161 (+0.08) |
| Page Budget %: Intro | 18.18 / 18.0 | 19.21 / 18.0 | 20.38 / 20.0 | 0.015* (-0.26) | 0.014* (-0.16) |
| Page Budget %: Related Work | 11.82 / 12.0 | 12.12 / 12.0 | 11.39 / 12.0 | 0.984 (-0.00) | 0.344 (-0.06) |
| Page Budget %: Method / Theory | 26.62 / 25.0 | 29.98 / 30.3 | 30.75 / 32.2 | 0.002** (-0.34) | <0.0001*** (-0.27) |
| Page Budget %: Experiments | 25.59 / 25.0 | 24.56 / 25.0 | 24.60 / 25.0 | 0.254 (+0.12) | 0.162 (+0.09) |
| Page Budget %: Analysis & Discussion | 17.79 / 15.6 | 14.12 / 11.7 | 12.88 / 10.6 | <0.0001*** (+0.45) | <0.0001*** (+0.31) |

### 2.2 Binary & Multi-Label Rigor / Craft Indicators (% of Papers)

| Feature | Best Paper (n=395) | Standard Accepted (n=100) | Rejected (n=30) | Best vs. Rej p (phi) | Best vs. Std p (phi) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Has Explicit Error Analysis | 75.2% | 64.0% | 46.7% | 0.001** (+0.16) | 0.034* (+0.10) |
| Reports Negative Results / Failures | 95.9% | 93.0% | 90.0% | 0.143 (+0.07) | 0.283 (+0.06) |
| Uses Takeaway / Finding Callout Boxes | 4.6% | 2.0% | 6.7% | 0.644 (-0.03) | 0.393 (+0.05) |
| Uses Bold Run-In Paragraph Lead-Ins | 97.2% | 94.0% | 86.7% | 0.016* (+0.15) | 0.126 (+0.07) |
| Reports Any Statistical Rigor (!= none) | 61.0% | 57.0% | 63.3% | 0.954 (-0.01) | 0.537 (+0.03) |
| Specific Methodological Limitations | 99.5% | 98.0% | 96.7% | 0.198 (+0.09) | 0.183 (+0.07) |
| Boilerplate or Missing Limitations | 0.5% | 2.0% | 3.3% | 0.198 (-0.09) | 0.183 (-0.07) |
| Baseline: SOTA | 93.2% | 95.0% | 96.7% | 0.709 (-0.04) | 0.661 (-0.03) |
| Baseline: Naive / Heuristic | 39.5% | 41.0% | 36.7% | 0.911 (+0.01) | 0.872 (-0.01) |
| Baseline: Human | 15.9% | 10.0% | 10.0% | 0.600 (+0.04) | 0.180 (+0.07) |
| Baseline: Theoretical Upper Bound | 1.0% | 1.0% | 0.0% | 1.000 (+0.03) | 1.000 (+0.00) |
| Baseline: Ablation Only | 55.9% | 60.0% | 63.3% | 0.552 (-0.04) | 0.537 (-0.03) |
| Stat Rigor: Confidence Intervals | 14.4% | 8.0% | 13.3% | 1.000 (+0.01) | 0.125 (+0.08) |
| Stat Rigor: Significance Tests | 26.6% | 19.0% | 3.3% | 0.009** (+0.14) | 0.152 (+0.07) |
| Stat Rigor: Seed Variance | 38.5% | 41.0% | 60.0% | 0.033* (-0.11) | 0.729 (-0.02) |
| Stat Rigor: Effect Sizes | 2.8% | 0.0% | 0.0% | 1.000 (+0.04) | 0.132 (+0.08) |
| Figure 1: Motivating Example | 25.6% | 29.0% | 23.3% | 0.957 (+0.01) | 0.569 (-0.03) |
| Figure 1: Main Empirical Finding | 19.7% | 10.0% | 33.3% | 0.124 (-0.09) | 0.033* (+0.10) |
| Figure 1: System Architecture | 16.7% | 19.0% | 16.7% | 1.000 (+0.00) | 0.693 (-0.02) |
| Figure 1: Conceptual Diagram | 35.2% | 38.0% | 20.0% | 0.136 (+0.08) | 0.684 (-0.02) |
| Figure 1: None | 2.8% | 4.0% | 6.7% | 0.232 (-0.06) | 0.517 (-0.03) |
| Contributions: Bulleted List | 38.5% | 44.0% | 43.3% | 0.740 (-0.03) | 0.372 (-0.05) |
| Contributions: Numbered RQs | 25.6% | 27.0% | 13.3% | 0.201 (+0.07) | 0.870 (-0.01) |
| Contributions: Inline Prose | 35.9% | 29.0% | 43.3% | 0.540 (-0.04) | 0.235 (+0.06) |

### 2.3 Categorical Distributions (3-Way Chi-Square)

#### Figure 1 Function (chi2=12.14, p=0.145, Cramér's V=0.11)

| Category | Best Paper | Standard Accepted | Rejected |
| --- | ---: | ---: | ---: |
| `conceptual_diagram` | 35.2% | 38.0% | 20.0% |
| `main_empirical_finding` | 19.7% | 10.0% | 33.3% |
| `motivating_example` | 25.6% | 29.0% | 23.3% |
| `none` | 2.8% | 4.0% | 6.7% |
| `system_architecture` | 16.7% | 19.0% | 16.7% |

#### Contribution Format (chi2=4.26, p=0.372, Cramér's V=0.06)

| Category | Best Paper | Standard Accepted | Rejected |
| --- | ---: | ---: | ---: |
| `bulleted_list` | 38.5% | 44.0% | 43.3% |
| `inline_prose` | 35.9% | 29.0% | 43.3% |
| `numbered_rqs` | 25.6% | 27.0% | 13.3% |

#### Limitations Specificity (chi2=9.93, p=0.042*, Cramér's V=0.10)

| Category | Best Paper | Standard Accepted | Rejected |
| --- | ---: | ---: | ---: |
| `boilerplate` | 0.5% | 1.0% | 0.0% |
| `none` | 0.0% | 1.0% | 3.3% |
| `specific_methodological` | 99.5% | 98.0% | 96.7% |

## 3. Top Statistically Significant Separators (p < 0.05, Ranked by Effect Size)

### 3.1 Best Paper vs. Rejected (Overall)

| Feature | Best Paper (n=395) | Rejected (n=30) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Page Budget %: Analysis & Discussion | 17.79 (med 15.6) | 12.88 (med 10.6) | +4.91 | Cliff's d = +0.45 | <0.0001*** | 0.001 |
| Main-Body Table Count | 3.82 (med 4.0) | 2.23 (med 2.0) | +1.58 | Cliff's d = +0.38 | 0.0005*** | 0.008 |
| Page Budget %: Method / Theory | 26.62 (med 25.0) | 30.75 (med 32.2) | -4.12 | Cliff's d = -0.34 | 0.002** | 0.015 |
| Sentences to Problem Statement | 4.01 (med 3.0) | 5.10 (med 4.0) | -1.09 | Cliff's d = -0.30 | 0.006** | 0.041 |
| Page Budget %: Intro | 18.18 (med 18.0) | 20.38 (med 20.0) | -2.21 | Cliff's d = -0.26 | 0.015* | 0.068 |
| Has Explicit Error Analysis | 75.2% | 46.7% | +28.5 pp | phi = +0.16 | 0.001** | 0.015 |
| Uses Bold Run-In Paragraph Lead-Ins | 97.2% | 86.7% | +10.5 pp | phi = +0.15 | 0.016* | 0.068 |
| Stat Rigor: Significance Tests | 26.6% | 3.3% | +23.2 pp | phi = +0.14 | 0.009** | 0.050 |
| Stat Rigor: Seed Variance | 38.5% | 60.0% | -21.5 pp | phi = -0.11 | 0.033* | 0.127 |

### 3.2 Best Paper vs. Standard Accepted (What Separates Award Winners from Good Papers)

| Feature | Best Paper (n=395) | Standard Accepted (n=100) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Page Budget %: Analysis & Discussion | 17.79 (med 15.6) | 14.12 (med 11.7) | +3.67 | Cliff's d = +0.31 | <0.0001*** | <0.0001 |
| Page Budget %: Method / Theory | 26.62 (med 25.0) | 29.98 (med 30.3) | -3.36 | Cliff's d = -0.27 | <0.0001*** | 0.0005 |
| Page Budget %: Intro | 18.18 (med 18.0) | 19.21 (med 18.0) | -1.04 | Cliff's d = -0.16 | 0.014* | 0.157 |
| Figure 1: Main Empirical Finding | 19.7% | 10.0% | +9.7 pp | phi = +0.10 | 0.033* | 0.229 |
| Has Explicit Error Analysis | 75.2% | 64.0% | +11.2 pp | phi = +0.10 | 0.034* | 0.229 |

### 3.3 Standard Accepted vs. Rejected (Acceptance Bar)

| Feature | Standard Accepted (n=100) | Rejected (n=30) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Main-Body Table Count | 3.70 (med 3.5) | 2.23 (med 2.0) | +1.47 | Cliff's d = +0.35 | 0.003** | 0.065 |
| Sentences to Problem Statement | 4.09 (med 3.0) | 5.10 (med 4.0) | -1.01 | Cliff's d = -0.28 | 0.017* | 0.193 |
| Figure 1: Main Empirical Finding | 10.0% | 33.3% | -23.3 pp | phi = -0.27 | 0.004** | 0.065 |
| Stat Rigor: Significance Tests | 19.0% | 3.3% | +15.7 pp | phi = +0.18 | 0.043* | 0.364 |

## 4. Venue-Stratified Analysis (`ACL/EMNLP` vs. `NeurIPS`)

### 4.1 Venue Toggle Differences: `ACL/EMNLP` Best Papers vs. `NeurIPS` Best Papers

Features below differ significantly between award-winning NLP (`ACL/EMNLP`) and ML (`NeurIPS`) papers and must be encoded as **Venue Toggles** rather than universal rules:

| Feature | ACL/EMNLP Best (n=351) | NeurIPS Best (n=44) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Main-Body Table Count | 4.06 (med 4.0) | 1.89 (med 1.0) | +2.17 | Cliff's d = +0.53 | <0.0001*** | <0.0001 |
| Total PDF Page Count | 22.65 (med 21.0) | 23.39 (med 15.0) | -0.74 | Cliff's d = +0.36 | 0.0001*** | 0.001 |
| Page Budget %: Intro | 17.87 (med 18.0) | 20.59 (med 20.0) | -2.72 | Cliff's d = -0.33 | 0.0002*** | 0.002 |
| Page Budget %: Analysis & Discussion | 18.14 (med 16.7) | 14.99 (med 15.0) | +3.15 | Cliff's d = +0.29 | 0.002** | 0.009 |
| Page Budget %: Related Work | 11.94 (med 12.0) | 10.81 (med 10.0) | +1.13 | Cliff's d = +0.27 | 0.003** | 0.014 |
| Has Explicit Error Analysis | 78.6% | 47.7% | +30.9 pp | phi = +0.23 | <0.0001*** | 0.0003 |
| Reports Negative Results / Failures | 97.4% | 84.1% | +13.3 pp | phi = +0.21 | 0.0007*** | 0.004 |
| Contributions: Inline Prose | 32.5% | 63.6% | -31.2 pp | phi = -0.20 | <0.0001*** | 0.001 |
| Specific Methodological Limitations | 100.0% | 95.5% | +4.5 pp | phi = +0.20 | 0.012* | 0.038 |
| Boilerplate or Missing Limitations | 0.0% | 4.5% | -4.5 pp | phi = -0.20 | 0.012* | 0.038 |
| Contributions: Bulleted List | 41.0% | 18.2% | +22.8 pp | phi = +0.15 | 0.006** | 0.021 |

- **Figure 1 Function** (`ACL/EMNLP` vs `NeurIPS` Best Papers): p=0.251, Cramér's V=0.12 — `conceptual_diagram`: ACL/EMNLP 36.2% vs NeurIPS 27.3%; `main_empirical_finding`: ACL/EMNLP 18.8% vs NeurIPS 27.3%; `motivating_example`: ACL/EMNLP 25.9% vs NeurIPS 22.7%; `none`: ACL/EMNLP 2.3% vs NeurIPS 6.8%; `system_architecture`: ACL/EMNLP 16.8% vs NeurIPS 15.9%
- **Contribution Format** (`ACL/EMNLP` vs `NeurIPS` Best Papers): p=0.0002***, Cramér's V=0.21 — `bulleted_list`: ACL/EMNLP 41.0% vs NeurIPS 18.2%; `inline_prose`: ACL/EMNLP 32.5% vs NeurIPS 63.6%; `numbered_rqs`: ACL/EMNLP 26.5% vs NeurIPS 18.2%
- **Limitations Specificity** (`ACL/EMNLP` vs `NeurIPS` Best Papers): p=0.004**, Cramér's V=0.14 — `boilerplate`: ACL/EMNLP 0.0% vs NeurIPS 4.5%; `specific_methodological`: ACL/EMNLP 100.0% vs NeurIPS 95.5%

### 4.2 Within-Venue Quality Deltas: `ACL/EMNLP` Best Paper vs. `ACL` Standard Accepted

| Feature | ACL/EMNLP Best (n=351) | ACL Standard (n=50) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Total PDF Page Count | 22.65 (med 21.0) | 19.52 (med 19.0) | +3.13 | Cliff's d = +0.23 | 0.009** | 0.311 |
| Uses Bold Run-In Paragraph Lead-Ins | 97.7% | 92.0% | +5.7 pp | phi = +0.11 | 0.050* | 0.844 |

### 4.3 Within-Venue Quality Deltas: `NeurIPS` Best Paper vs. `NeurIPS` Standard Accepted

| Feature | NeurIPS Best (n=44) | NeurIPS Standard (n=50) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Total PDF Page Count | 23.39 (med 15.0) | 26.06 (med 25.0) | -2.67 | Cliff's d = -0.42 | 0.0004*** | 0.014 |
| Contributions: Inline Prose | 63.6% | 28.0% | +35.6 pp | phi = +0.36 | 0.001** | 0.019 |
| Contributions: Bulleted List | 18.2% | 50.0% | -31.8 pp | phi = -0.33 | 0.003** | 0.030 |
| Page Budget %: Method / Theory | 27.56 (med 25.0) | 32.34 (med 32.2) | -4.79 | Cliff's d = -0.32 | 0.007** | 0.058 |
| Page Budget %: Analysis & Discussion | 14.99 (med 15.0) | 11.36 (med 10.0) | +3.63 | Cliff's d = +0.31 | 0.009** | 0.060 |
| Main-Body Table Count | 1.89 (med 1.0) | 2.88 (med 2.5) | -0.99 | Cliff's d = -0.26 | 0.029* | 0.141 |
| Figure 1: Main Empirical Finding | 27.3% | 8.0% | +19.3 pp | phi = +0.26 | 0.027* | 0.141 |

### 4.4 ML-Conference Quality Delta: `NeurIPS` Best Paper vs. `ICLR` Rejected

| Feature | NeurIPS Best (n=44) | ICLR Rejected (n=30) | Delta | Effect Size | p-value | FDR q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sentences to Problem Statement | 3.93 (med 3.0) | 5.10 (med 4.0) | -1.17 | Cliff's d = -0.34 | 0.011* | 0.380 |
| Contributions: Bulleted List | 18.2% | 43.3% | -25.2 pp | phi = -0.27 | 0.036* | 0.593 |

## 5. Top Quantitative Anti-Patterns (Disproportionately Enriched in Rejected / Weak Papers)

- **Page Budget %: Method / Theory:** higher in Rejected (30.75, med 32.2) vs. Best Papers (26.62, med 25.0; Cliff's d=-0.34, p=0.002).
- **Sentences to Problem Statement:** higher in Rejected (5.10, med 4.0) vs. Best Papers (4.01, med 3.0; Cliff's d=-0.30, p=0.006).
- **Page Budget %: Intro:** higher in Rejected (20.38, med 20.0) vs. Best Papers (18.18, med 18.0; Cliff's d=-0.26, p=0.015).
- **Stat Rigor: Seed Variance:** 60.0% in Rejected vs. 38.5% in Best Papers (-21.5 pp, phi=-0.11, p=0.033).

### Top Missing-Rigor Deficits in Rejected Papers (Features Best Papers Include Significantly More Often)

- **Missing `Has Explicit Error Analysis`:** present in 75.2% of Best Papers vs. only 46.7% of Rejected papers (+28.5 pp, phi=+0.16, p=0.001).
- **Missing `Uses Bold Run-In Paragraph Lead-Ins`:** present in 97.2% of Best Papers vs. only 86.7% of Rejected papers (+10.5 pp, phi=+0.15, p=0.016).
- **Missing `Stat Rigor: Significance Tests`:** present in 26.6% of Best Papers vs. only 3.3% of Rejected papers (+23.2 pp, phi=+0.14, p=0.009).

## 6. Selected Representative Exemplar Excerpts (n=15, Passed to Step 6)

- **[best_paper_acl]** `acl_best_0002` (ACL 2022, best_paper): "We say that a representation is speculative when a symbol in the representation encodes a commitment to a certain syntactic decision, but the evidence for that decision is not present in the corresponding prefix of the input." *(Calibration: The authors calibrate claims carefully, using precise technical criteria to define 'non-speculative incrementality' (Section 1) and acknowledging trade-offs such as the read-out network being bidirectional even though the encoder is unidirectional (Section 3). They hedge findings regarding linguistic feature hierarchies as an observable 'rough order' derived via manual inspection rather than making sweeping claims of universal representations.)*
- **[best_paper_acl]** `acl_best_0005` (ACL 2022, best_paper): "To investigate the difficulty of quantizing generative PLMs, we find that the learned embeddings tend to be homogeneous and hard to distinguish due to the reduced capacity caused by quantization, while the weight distributions also vary significantly across different modules and different Transformer layers." *(Calibration: The authors calibrate their claims by providing dynamic clipping and contrastive distillation formulations, while acknowledging that error accumulation across auto-regressive decoding makes low-bit generative quantization harder than BERT (Section 2.2). Claims regarding superior performance are validated across multiple tasks and architectures.)*
- **[best_paper_acl]** `acl_best_0006` (ACL 2022, best_paper): "While machine translation adds more noise to the data, evaluating on this dataset is still relevant because all models compared have to cope with the same noise. To understand this translation noise, we also run user evaluation experiments, whereby four volunteers proficient in both English and Kinyarwanda evaluated a random sample of 6000 translated GLUE examples, and assigned a score to each example on a scale from 1 to 4" *(Calibration: The authors frame their contributions with appropriate qualification, noting that machine translation of GLUE adds noise to data (Section 3.2) and explicitly acknowledging that POS tagger noise impacts performance (Section 3.3). They hedge claims about syntactic regularities by noting that relative positional bias needs more systematic investigation in future research (Section 3.3).)*
- **[best_paper_acl]** `acl_best_0007` (ACL 2022, best_paper): "Presenting individuals with readable medical information that contains factual errors is probably worse than providing no such access at all." *(Calibration: The authors appropriately hedge claims regarding model behaviors by noting observational trends (e.g., Section 7 notes that model substitution behavior 'is probably a model bias rather than something picked up from the data' and Section 6 notes correlations between length reduction and deletion errors). They refrain from over-broad causal claims, acknowledging limitations in automatic classifier performance and sample sizes.)*
- **[best_paper_emnlp]** `emnlp_best_0243` (EMNLP 2024, best_paper): "While harms have so far been implied, or inferred from automatic scores as a proxy for downstream impact, here we empirically show that gender bias can bring unfair service disparities. What's more, we quantify bias with measures that are more meaningful for potentially impacted individuals: workload and economic costs." *(Calibration: The authors appropriately hedge their scope by explicitly noting that experiments rely on a binary gender setup and controlled post-editing instructions on specific language pairs and benchmarks, cautioning against uncritical generalization to non-binary identities, unmeasured cognitive loads, or non-gendered languages (Section 7 & 8). Concurrently, they establish strong empirical findings regarding the causal impact of bias on technical/temporal effort (Section 4 & 5).)*
- **[best_paper_emnlp]** `emnlp_best_0244` (EMNLP 2024, best_paper): "We find that text-based explanations lead to significant over-reliance, which is alleviated by combining them with saliency maps. We also observe that the quality of explanations, that is, how much factually correct information they entail, and how much this aligns with AI correctness, significantly impacts the usefulness of the different explanation types." *(Calibration: The authors calibrate their claims well by evaluating human-AI collaboration under realistic conditions of imperfect AI and imperfect XAI. Rather than claiming XAI always helps, they explicitly quantify regimes where explanations harm vs. help human performance, using Generalized Linear Mixed-Effects Models (GLMMs) with explicit hypothesis testing and confidence intervals.)*
- **[best_paper_neurips]** `neurips_best_0373` (NeurIPS 2015, best_paper): "If the boundary-crossing outliers are not ignored in training, they introduce large, difficult to correct error terms in the objective, and training does not converge. During testing, however, we still apply the fully-convolutional RPN to the entire image." *(Calibration: The authors hedge pragmatic design decisions such as 4-step alternating training rather than end-to-end joint optimization ('While this joint optimizing is an interesting question for future work, we develop a pragmatic 4-step training algorithm...'), while maintaining strong empirical claims regarding speedup and mAP accuracy improvements over Selective Search on PASCAL VOC benchmarks.)*
- **[best_paper_neurips]** `neurips_best_0375` (NeurIPS 2020, best_paper): "While zero-shot performance improves steadily with model size, few-shot performance increases more rapidly, demonstrating that larger models are more proficient at in-context learning." *(Calibration: The authors calibrate claims well by identifying specific performance gaps (e.g., noting WiC performance is equivalent to random chance in Section 3.4 and acknowledging lack of bidirectionality in Section 5). Strong empirical claims regarding scaling laws and in-context learning are supported across 42 benchmarks.)*
- **[best_paper_neurips]** `neurips_best_0380` (NeurIPS 2021, best_paper): "To evaluate how close a generation model's distribution is to that of human-written text, we must consider two types of errors: (I) where the model assigns high probability to sequences which do not resemble human-written text, and, (II) where the model distribution does not cover the human distribution, i.e., it fails to yield diverse samples." *(Calibration: The authors introduce MAUVE as a scalar comparison measure for open-ended text generation using quantized low-dimensional divergence frontiers. Empirical claims are appropriately calibrated, noting that while MAUVE correlates strongly with human judgments and captures properties like generation length and decoding trade-offs, its absolute values can vary with the quantization method.)*
- **[standard_acl]** `acl_stan_0468` (ACL 2022, standard_accepted): "At the end of training, the recently exposed samples attract more attention and tend to have lower losses, while earlier samples are partially forgotten by the model and have higher losses. In short, training samples receive imbalanced attention from the model, which mainly depends on the time when the model last saw the training sample (i.e., the data order of the last training epoch)." *(Calibration: The authors frame imbalanced training as a fundamental issue stemming from mini-batch gradient descent (Section 1 & 3) and validate it across multiple tasks via correlation metrics. They hedge performance predictions appropriately when discussing high-resource settings, noting improvements are smaller on less affected datasets (Section 6.2).)*
- **[standard_acl]** `acl_stan_0470` (ACL 2022, standard_accepted): "Firstly, existing work on emotional chatting learns to predict user emotion using a conversation-level emotion label, which is too coarse-grained and static to the conversation context. However, emotion is complex and user emotion intensity will change during the developing of the conversation. It is thus a necessity to tell seeker's fine-grained mental state at each utterance." *(Calibration: The authors calibrate claims by reporting automatic and human evaluation results on the ESConv benchmark (Section 5), while appropriately limiting scope in Section 8 by stating that the model is designed for emotional support conversation and does not claim to offer treatments or diagnosis for risky situations like self-harm.)*
- **[standard_neurips]** `neurips_stan_0524` (NeurIPS 2023, standard_accepted): "The residual expansion method introduced in this paper does not adapt to the inter-layer importance and runtime cost discrepancies. An interesting future work would thus consist in applying more expansion orders on the most important layers w.r.t. the model accuracy, as well as using fewer orders for the most computationally expensive layers." *(Calibration: The authors introduce REx with concrete theoretical bounds on maximum error (Equation 4, Section 3.1) and validate these bounds against empirical measurements in Section 4.4 and Table 4. They hedge their claims by explicitly stating that while theoretical convergence holds, residual expansion introduces non-negligible computational overhead (Section 3.2), which motivates their group-sparse expansion formulation.)*
- **[rejected_anti_pattern]** `iclr_reje_0426` (ICLR 2024, rejected): "To the best of our knowledge, our bounds of n^{O(k)} log(1/ε) iterations needed for learning degree k polynomials on both losses are better than any previous bounds in the Boolean setting, which is a consequence of not using any convexity of the problem in our analysis." *(Calibration: The authors calibrate their theoretical contributions by explicitly framing upper bounds in terms of gradient descent capabilities under well-defined Fourier assumptions, hedging that results hold with specified high probability. However, they make strong statements regarding optimal SQ lower bounds matching GD bounds without exploring broader optimization variants.)*
- **[rejected_anti_pattern]** `iclr_reje_0416` (ICLR 2020, rejected): "Theorem 2 (Impossibility of Semantic Censorship). For a model output x to a user u if Assumption 1 holds and the user has access to an arbitrary and unknown translation function g^-1, then the set of semantically permissible strings P in {empty_set, Sigma^n}." *(Calibration: The authors frame their findings as formal theoretical impossibility results and undecidability proofs (e.g., mapping censorship to Rice's theorem and demonstrating output censorship impossibility via string bijections). They appropriately qualify these claims in 'Practical Implications' subsections by acknowledging that real-world LLMs deal with bounded inputs/outputs and finite memory.)*
- **[rejected_anti_pattern]** `iclr_reje_0430` (ICLR 2024, rejected): "Our main contributions are: (1) We are the first to establish a well-defined relationship between graph frequencies and homophily ratios. We empirically and theoretically show that the more homophilous the graph is, the more beneficial the low-frequency is; while the more heterophilous the graph is, the more beneficial the high-frequency is." *(Calibration: The authors calibrate theoretical proofs (Theorems 1 & 2) with empirical findings on synthetic CSBM graphs to establish correlations between graph homophily and spectral frequency importance. Strong statements regarding adaptive shape regularization improving representation discriminability are supported by explicit mathematical derivations in Appendix A and node classification experiments.)*
