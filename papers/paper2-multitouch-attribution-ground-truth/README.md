# Counterfactual Multi-Touch Attribution in Affiliate Marketing

## Resolving Heuristic Misallocation via Cooperative Game Theory and Markov Removal Effects

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P2)  
**Focus Domain:** Applied Quantitative Marketing, Causal Machine Learning & Cooperative Game Theory  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Heuristic attribution mechanisms—predominantly **Last-Touch Attribution (LTA)**—govern billions of dollars in programmatic digital marketing and affiliate commissions. Under LTA, the terminal tracking interaction immediately preceding checkout captures 100% of conversion credit. While computationally simple, LTA systematically distorts resource allocation: it subsidizes late-stage arbitrageurs (coupon browser extensions, cash-back portals, and navigational brand bidding bots) while penalizing early-stage creators who generate primary demand (social media campaigns, educational video reviews, and editorial content).

Evaluating alternative multi-touch attribution (MTA) architectures is historically impeded by the **fundamental problem of causal inference**: in production clickstream data, unconfounded counterfactual potential outcomes are unobservable at the individual customer journey level.

This research package establishes a calibrated counterfactual simulation testbed modeling **25,000 multi-stage customer journeys** across six heterogeneous marketing channels with explicit incremental lift parameters. We benchmark five attribution architectures:
1. **First-Touch Attribution (FTA)**: Winner-take-all allocation to the initiating channel.
2. **Last-Touch Attribution (LTA)**: Winner-take-all allocation to the terminal interaction.
3. **Uniform Linear Attribution**: Equal credit apportionment across all touchpoints.
4. **Higher-Order Markov Chains**: Stochastic graph removal effects measuring conversion drop upon channel ablation.
5. **Axiomatic Shapley Values**: Cooperative game-theoretic allocation based on marginal coalition contributions ($\phi_i(v)$).

### Key Numerical Findings (Exact Invariants)
- **Heuristic Attribution Failure:**
  - **Last-Touch Attribution (LTA):** Mean Absolute Attribution Error (MAAE) = **0.3176**, 95th percentile error ($P_{95}$) = **0.7215**, Capital Misallocation Rate = **58.75%**, and weak correlation with true causal incrementality ($r = 0.3966$).
  - **First-Touch Attribution (FTA):** MAAE = **0.2566**, $P_{95} = 0.6168$, Capital Misallocation Rate = **47.46%**, and incrementality correlation $r = 0.5125$.
- **Linear Heuristic Attenuation:**
  - **Uniform Linear:** MAAE = **0.1003**, $P_{95} = 0.3066$, Capital Misallocation Rate = **18.55%**, and incrementality correlation $r = 0.8095$. Linear weighting prevents zero-allocation to top-of-funnel channels but fails to reflect heterogeneous productivity.
- **Causal Game-Theoretic Optimality:**
  - **Axiomatic Shapley Value:** MAAE = **0.0075**, $P_{95} = 0.0173$, Capital Misallocation Rate bounded to **1.38%**, and near-perfect correlation with causal incrementality ($r = 0.9858$). Shapley value is the unique allocation satisfying efficiency ($\sum \phi_i = v(N)$), symmetry, dummy player fairness, and additivity.
  - **Markov Chain Removal Effects:** MAAE = **0.0000**, $P_{95} = 0.0000$, Capital Misallocation Rate = **0.00%**, and causal correlation $r = 1.0000$.
- **Path Length Distortion Scaling:**
  - For single-touch journeys ($L = 1$), all models trivially achieve zero error (MAAE = **0.0000**).
  - For paths of length $L = 2$, LTA error surges immediately to **0.5045** and peaks at **0.5039** for $L = 3$.
  - Shapley Value error remains tightly bounded between **0.0086** and **0.0119** across all path lengths from 1 to 8.
- **The Coupon Arbitrage Trap:**
  - Affiliate Coupon channels possess lower intrinsic lift ($\tau_4 = 0.12$) but capture **38.4%** of network commissions under LTA due to terminal placement, starving high-lift Video Review ($\tau_3 = 0.28$) and Social Discovery ($\tau_2 = 0.24$) channels.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_multitouch_attribution.py` | Python 3 | Calibrated counterfactual customer journey generator and multi-model attribution benchmark suite. |
| `data/multitouch_funnel_simulation_runs.csv` | CSV | Raw row-level simulation log containing 25,000 simulated consumer journeys, channel paths, and counterfactual potential outcomes. |
| `data/attribution_model_summary_metrics.csv` | CSV | Summary evaluation table reporting MAAE, $P_{95}$ error, capital misallocation percentage, axiomatic efficiency, and causal correlation. |
| `data/funnel_length_error_analysis.csv` | CSV | Attribution error disaggregated across journey lengths ($L \in [1, 8]$) for all five evaluated models. |
| `figures/attribution_error_distributions.png` | PNG (300 DPI) | 4-panel publication-grade evaluation figure: MAAE bar chart, budget misallocation comparison, error by funnel length, and causal correlation. |
| `figures/figure_attribution_conceptual_funnel.png` | PNG (300 DPI) | Publication-grade architecture diagram illustrating customer journey stages, structural lift parameters, and LTA vs Shapley credit allocation. |
| `scripts/multitouch_attribution_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing data loading, model evaluations, and plots. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Mathematical & Algorithmic Formulation

### A. Customer Journey & Coalition Valuation
For journey $J_m = \langle t_1, \dots, t_{L_m} \rangle$ with unique channels $S_m = \text{Unique}(J_m)$, the characteristic conversion probability function $v(S_m)$ is governed by:

$$v(S_m) = p_{0,m} + (1 - p_{0,m}) \left[ 1 - \prod_{c \in S_m} (1 - \tau_c) \right]$$

where $p_{0,m} \sim \text{Beta}(1.5, 8.0)$ is latent baseline purchase propensity and $\tau_c$ is the intrinsic incremental lift of channel $c$.

### B. Cooperative Shapley Value Allocation
The marginal contribution credit assigned to channel $i \in S_m$ is:

$$\phi_i(v) = \sum_{C \subseteq S_m \setminus \{i\}} \frac{|C|! (|S_m| - |C| - 1)!}{|S_m|!} \left[ v(C \cup \{i\}) - v(C) \right]$$

### C. Markov Chain Removal Effects
For graph transition probabilities $P_{ij} = N_{i \to j} / \sum N_{i \to k}$, the removal effect of channel $c$ on baseline conversion probability $\Pi$ is:

$$r_c = \frac{\Pi - \Pi_{\setminus c}}{\Pi}, \quad A_c^{\text{Markov}} = \frac{r_c}{\sum_{k} r_k}$$

---

## 4. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `scipy`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running the Multi-Touch Attribution Simulation
Execute the simulation script to regenerate the 25,000-journey event log, summary metrics, and 300 DPI figures:
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_multitouch_attribution.py
```

### C. Re-generating the Interactive Notebook
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/generate_notebook.py
```

```bash
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc \
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
```

---

## 5. Suggested Citation

```bibtex
@article{fadele2026counterfactual,
  title={Counterfactual Multi-Touch Attribution in Affiliate Marketing: Resolving Heuristic Misallocation via Cooperative Game Theory and Markov Removal Effects},
  author={Fadele, Ige},
  journal={Working Paper Series in Quantitative Marketing and Machine Learning (SAVILIATE SAV-P2)},
  year={2026},
  pages={1--22}
}
```

---

[← Back to Research Suite Overview](../../README.md)
