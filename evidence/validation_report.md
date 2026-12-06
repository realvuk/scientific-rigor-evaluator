# Blind Validation Report (Held-Out Test Set)

- **Compiled Skill:** `outputs/scientific_rigor_skill.md` (synthesized with `gemini-4-neon`)
- **Blind Evaluator Model:** `gemini-4-neon`
- **Held-Out Test Papers Evaluated:** **40** (`20` `best_paper` vs. `20` `rejected`)

## 1. Headline Discrimination Metrics

| Metric | Value |
| --- | ---: |
| **Overall ROC-AUC (`overall_rigor_score`)** | **0.9075** |
| Pass 1 ROC-AUC (Framing & Narrative) | 0.8838 |
| Pass 2 ROC-AUC (Rigor & Evidence) | 0.9038 |
| Pass 3 ROC-AUC (Claim-Evidence Audit) | 0.9150 |
| **Direct Binary Accuracy (`predicted_tier`)** | **72.5%** (29/40) |
| Precision / Recall / F1 (`best_paper`) | 100.0% / 45.0% / 62.1% |
| Optimal-Threshold Accuracy (score >= 51.0) | 82.5% |
| Mann-Whitney U p-value (`best_paper` vs. `rejected`) | 1.08e-05 |
| Cohen's d separation | +1.92 |

## 2. Confusion Matrix (`predicted_tier`)

| True \ Predicted | `best_paper` | `rejected` | Total |
| --- | ---: | ---: | ---: |
| **`best_paper`** | 9 | 11 | 20 |
| **`rejected`** | 0 | 20 | 20 |

## 3. Score Distributions by Tier & Venue

| Group | n | Overall Mean ± SD (Med) | Pass 1 Mean | Pass 2 Mean | Pass 3 Mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best Paper (All) | 20 | 68.8 ± 12.4 (68.6) | 7.54 | 6.52 | 6.65 |
| Rejected (All) | 20 | 46.9 ± 10.4 (47.8) | 5.54 | 4.26 | 4.40 |
| ACL Best Paper | 12 | 67.3 ± 10.4 (66.8) | 7.55 | 6.26 | 6.47 |
| EMNLP Best Paper | 6 | 72.8 ± 12.7 (76.7) | 7.62 | 7.12 | 7.12 |
| NeurIPS Best Paper | 2 | 65.8 ± 28.0 (65.8) | 7.25 | 6.25 | 6.35 |
| ICLR Rejected | 20 | 46.9 ± 10.4 (47.8) | 5.54 | 4.26 | 4.40 |

## 4. Misclassification Error Analysis (11 papers)

| Paper ID | Venue | True Tier | Predicted | Score | P1 / P2 / P3 | Key Note |
| --- | --- | --- | --- | ---: | --- | --- |
| `emnlp_best_0346` | EMNLP | `best_paper` | `rejected` | 69.2 | 7.5/6.8/6.5 | No real human evaluation and reliance on a single 1,000-item synthetic dataset, creating LLM-on-LLM circularit |
| `acl_best_0049` | ACL | `best_paper` | `rejected` | 68.0 | 7.0/6.5/7.0 | Complete absence of explicit error analysis or qualitative inspection of translation outputs, leaving the caus |
| `acl_best_0242` | ACL | `best_paper` | `rejected` | 68.0 | 7.5/6.2/6.8 | Complete absence of inferential statistical rigor: no significance tests, confidence intervals, effect sizes,  |
| `acl_best_0021` | ACL | `best_paper` | `rejected` | 65.5 | 8.0/5.5/6.5 | Complete absence of statistical significance tests, confidence intervals, or even variance/error bars across a |
| `acl_best_0103` | ACL | `best_paper` | `rejected` | 62.2 | 7.2/5.5/6.2 | Complete absence of statistical rigor: no significance tests, confidence intervals, effect sizes, or even mult |
| `acl_best_0180` | ACL | `best_paper` | `rejected` | 61.0 | 7.0/5.5/6.0 | Complete absence of statistical rigor: zero significance tests, confidence intervals, or variance reporting ac |
| `acl_best_0166` | ACL | `best_paper` | `rejected` | 58.0 | 7.5/5.2/4.8 | Direct figure-text contradiction in Figure 6a: the text and caption claim r=0.63 between priming strength and  |
| `acl_best_0237` | ACL | `best_paper` | `rejected` | 57.0 | 7.5/4.8/5.2 | Complete absence of statistical rigor or uncertainty reporting (no significance tests, confidence intervals, o |
| `acl_best_0127` | ACL | `best_paper` | `rejected` | 51.0 | 6.0/4.5/5.0 | Complete absence of statistical rigor: no significance tests, confidence intervals, effect sizes, or optimizat |
| `emnlp_best_0293` | EMNLP | `best_paper` | `rejected` | 49.0 | 4.5/5.0/5.2 | Completely omits an explicit error analysis section or failure taxonomy, and allocates <5% of the main body to |
| `neurips_best_0372` | NeurIPS | `best_paper` | `rejected` | 46.0 | 5.5/4.0/4.5 | Complete absence of statistical rigor: no significance tests, confidence intervals, effect sizes, or multi-see |

## 5. Full Held-Out Paper Scores

| Paper ID | Venue | True Tier | Pred Tier | Overall | P1 | P2 | P3 | Title |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `acl_best_0023` | ACL | `best_paper` | `best_paper` | 86.0 | 9.0 | 8.6 | 8.2 | What the DAAM: Interpreting Stable Diffusion Using Cross Att |
| `neurips_best_0409` | NeurIPS | `best_paper` | `best_paper` | 85.6 | 9.0 | 8.5 | 8.2 | 1000 Layer Networks for Self-Supervised RL: Scaling Depth Ca |
| `emnlp_best_0356` | EMNLP | `best_paper` | `best_paper` | 83.5 | 8.2 | 8.5 | 8.3 | XYB ENCH: Can LLMs Respond Pragmatically to Queries with Mis |
| `acl_best_0102` | ACL | `best_paper` | `best_paper` | 82.5 | 8.5 | 8.2 | 8.0 | Causal Estimation of Memorisation Profiles |
| `emnlp_best_0312` | EMNLP | `best_paper` | `best_paper` | 81.5 | 8.7 | 8.0 | 7.8 | Measuring Chain of Thought Faithfulness by Unlearning Reason |
| `emnlp_best_0322` | EMNLP | `best_paper` | `best_paper` | 77.4 | 8.8 | 7.2 | 7.4 | OPTI MER: Optimal Distribution Vector Merging Is Better than |
| `emnlp_best_0339` | EMNLP | `best_paper` | `best_paper` | 76.0 | 8.0 | 7.2 | 7.5 | From Token Probabilities to Semantic Constraints: Towards De |
| `acl_best_0153` | ACL | `best_paper` | `best_paper` | 75.0 | 7.2 | 7.8 | 7.4 | A New Formulation of Zipf’s Meaning-Frequency Law through Co |
| `acl_best_0203` | ACL | `best_paper` | `best_paper` | 73.0 | 8.2 | 6.8 | 6.5 | CxMP: A Linguistic Minimal-Pair Benchmark for Evaluating Con |
| `emnlp_best_0346` | EMNLP | `best_paper` | `rejected` | 69.2 | 7.5 | 6.8 | 6.5 | Rethinking Clustering as a Conversational Supervision Proble |
| `acl_best_0049` | ACL | `best_paper` | `rejected` | 68.0 | 7.0 | 6.5 | 7.0 | Neural Machine Translation Methods for Translating Text to S |
| `acl_best_0242` | ACL | `best_paper` | `rejected` | 68.0 | 7.5 | 6.2 | 6.8 | Agentic Memory: Learning Unified Long-Term and Short-Term Me |
| `iclr_reje_0441` | ICLR | `rejected` | `rejected` | 68.0 | 7.5 | 6.5 | 6.5 | 000 LEARNING CODE PREFERENCE VIA SYNTHETIC EVOLUTION |
| `iclr_reje_0451` | ICLR | `rejected` | `rejected` | 66.7 | 8.0 | 5.8 | 6.5 | 000 NOT ALL LLM REASONERS ARE CREATED EQUAL |
| `acl_best_0021` | ACL | `best_paper` | `rejected` | 65.5 | 8.0 | 5.5 | 6.5 | SCOTT: Self-Consistent Chain-of-Thought Distillation |
| `acl_best_0103` | ACL | `best_paper` | `rejected` | 62.2 | 7.2 | 5.5 | 6.2 | CHECK WHY: Causal Fact Verification via Argument Structure |
| `acl_best_0180` | ACL | `best_paper` | `rejected` | 61.0 | 7.0 | 5.5 | 6.0 | Saber: Efficient Sampling with Adaptive Acceleration and Bac |
| `acl_best_0166` | ACL | `best_paper` | `rejected` | 58.0 | 7.5 | 5.2 | 4.8 | IMPLICIT MEM BENCH: Measuring Unconscious Behavioral Adaptat |
| `iclr_reje_0449` | ICLR | `rejected` | `rejected` | 58.0 | 6.8 | 5.2 | 5.5 | 000 MODEL COLLAPSE IN THE SELF -CONSUMING CHAIN 002 OF DIFFU |
| `iclr_reje_0444` | ICLR | `rejected` | `rejected` | 58.0 | 6.8 | 5.2 | 5.5 | 000 TESTING THE LIMITS OF JAILBREAKING WITH THE PUR - 002 PL |
| `acl_best_0237` | ACL | `best_paper` | `rejected` | 57.0 | 7.5 | 4.8 | 5.2 | Maximizing Local Entropy Where It Matters: Prefix-Aware Loca |
| `iclr_reje_0452` | ICLR | `rejected` | `rejected` | 51.6 | 6.2 | 4.5 | 5.0 | 000 FACTOR GRAPH OPTIMIZATION OF ERROR - 002 CORRECTING CODE |
| `acl_best_0127` | ACL | `best_paper` | `rejected` | 51.0 | 6.0 | 4.5 | 5.0 | Capability Salience Vector: Fine-grained Alignment of Loss a |
| `emnlp_best_0293` | EMNLP | `best_paper` | `rejected` | 49.0 | 4.5 | 5.0 | 5.2 | RALS: Resources and Baselines for Romanian Automatic Lexical |
| `iclr_reje_0429` | ICLR | `rejected` | `rejected` | 49.0 | 5.5 | 4.5 | 4.8 | FED GP: BUFFER - BASED GRADIENT PROJECTION FOR CONTINUAL FED |
| `iclr_reje_0443` | ICLR | `rejected` | `rejected` | 49.0 | 5.8 | 4.8 | 4.2 | 000 ALICE IN WONDERLAND: SIMPLE TASKS REVEAL 002 SEVERE GENE |
| `iclr_reje_0453` | ICLR | `rejected` | `rejected` | 48.0 | 5.5 | 4.5 | 4.5 | MECHANISTIC INTERPRETATIONS AT MULTIPLE |
| `iclr_reje_0464` | ICLR | `rejected` | `rejected` | 48.0 | 5.5 | 4.5 | 4.5 | 000 HYPERPARAMETER OPTIMIZATION VIA 002 INTERACTING WITH PRO |
| `iclr_reje_0421` | ICLR | `rejected` | `rejected` | 48.0 | 5.5 | 4.5 | 4.5 | OVERCOMING THE STABILITY GAP IN CONTINUAL LEARNING |
| `iclr_reje_0432` | ICLR | `rejected` | `rejected` | 47.5 | 6.0 | 4.0 | 4.5 | GRAPH - LEVEL REPRESENTATION LEARNING WITH JOINT -EMBEDDING  |
| `iclr_reje_0439` | ICLR | `rejected` | `rejected` | 46.0 | 5.5 | 4.0 | 4.5 | BADL OSS: BACKDOOR DETECTION VIA LOSS DYNAMICS |
| `neurips_best_0372` | NeurIPS | `best_paper` | `rejected` | 46.0 | 5.5 | 4.0 | 4.5 | Distributed Representations of Words and Phrases and their C |
| `iclr_reje_0460` | ICLR | `rejected` | `rejected` | 46.0 | 5.5 | 4.0 | 4.5 | 000 ADVANCING FEW - SHOT CONTINUAL LEARNING VIA 002 SELECTIV |
| `iclr_reje_0418` | ICLR | `rejected` | `rejected` | 41.0 | 5.2 | 3.8 | 3.5 | REINFORCEMENT LEARNING FOR NODE SELECTION IN BRANCH - AND -B |
| `iclr_reje_0437` | ICLR | `rejected` | `rejected` | 40.0 | 4.5 | 4.0 | 3.5 | LEARNING TO BRANCH WITH OFFLINE REINFORCE - MENT LEARNING |
| `iclr_reje_0433` | ICLR | `rejected` | `rejected` | 39.5 | 4.5 | 3.5 | 4.0 | OUT -O F -DISTRIBUTION DETECTION WITH SMOOTH TRAINING |
| `iclr_reje_0459` | ICLR | `rejected` | `rejected` | 36.5 | 4.5 | 3.5 | 3.0 | 000 UNDERSTANDING THE DESIGN PRINCIPLES OF LINK 002 PREDICTI |
| `iclr_reje_0424` | ICLR | `rejected` | `rejected` | 36.0 | 4.5 | 3.0 | 3.5 | PDED: REVITALIZE PHYSICS LAWS SUBMERGED IN DATA INFORMATION  |
| `iclr_reje_0436` | ICLR | `rejected` | `rejected` | 31.0 | 4.0 | 2.5 | 3.0 | LEARNABLE INVISIBLE BACKDOOR FOR DIFFUSION MODELS |
| `iclr_reje_0442` | ICLR | `rejected` | `rejected` | 29.2 | 3.5 | 2.8 | 2.5 | 000 DATASET FOR IMAGE - BASED ANALYSIS OF MINERAL 002 FERTIL |
