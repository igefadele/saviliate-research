# Multi-Tier Commission Structures vs. Pyramid-Scheme Boundaries

## An Economic Mechanism Design and Regulatory Analysis

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P5)  
**Focus Domain:** Mechanism Design, Network Economics, Consumer Protection Law & Antitrust  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Digital performance marketing networks increasingly experiment with multi-tier referral programs that compensate affiliates for onboarding sub-affiliates. While multi-tier structures can accelerate market expansion in emerging digital economies, they operate near the contested legal-economic boundary separating legitimate direct selling from unlawful pyramid promotional schemes.

This research package formalizes the legal *Koscot* doctrine and Nigerian FCCPA 2018 Section 127 into an ex-ante mechanism design model, deriving mathematical solvency theorems and platform invariants.

### Key Theoretical & Numerical Invariants
- **Theorem 1 (Retail Margin Solvency):**
  - A multi-tier network is financially solvent across unbounded depth if and only if aggregate commissions are bounded by unit gross margins: $\sum_{k=0}^K r_k \le M = P - C$.
  - Lawful programs are funded by external consumers ($C_E$), requiring zero network expansion to maintain solvency.
- **Theorem 2 (The Ponzi Transfer of Headage Bounties):**
  - In an $m$-ary recruitment tree where commissions are derived from recruitment bounties ($B > 0, q^E = 0$), the proportion of terminal losing participants converges to:
    $$\lim_{D \to \infty} \rho(D) = \frac{m - 1}{m}$$
  - For $m = 2$: 50.0% of all participants lose money.
  - For $m = 3$: 66.7% of all participants lose money (in a 6-tier tree, 729 of 1,092 participants lose 100% of their entry fee).
  - For $m = 5$: 80.0% of all participants lose money.
  - For $m = 10$: 90.0% of all participants lose money.
- **Algorithmic Platform Guardrails:**
  - Invariant 1: Zero Headage Bounties ($B = 0$).
  - Invariant 2: Retail Margin Payout Cap ($\sum r_k \le P - C$).
  - Invariant 3: Automated Non-Participant Segregation ($\text{Consumer ID} \notin \mathcal{V}$).
  - Invariant 4: 70% External Retail Demand Rule ($\kappa \ge 0.70$).

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_pyramid_boundaries.py` | Python 3 | Tree cascade simulation script modeling population growth, terminal loss ratios, and welfare transfers. |
| `data/pyramid_solvency_cascade_metrics.csv` | CSV | Analytical dataset tracking participants, terminal counts, and loss ratios across $m \in \{2, 3, 5, 10\}$ and $D \in [1, 15]$. |
| `figures/figure_pyramid_vs_affiliate_tree.png` | PNG (300 DPI) | Architectural tree comparison: Lawful multi-tier affiliate structure vs unlawful pyramid scheme under Koscot/FCCPA standards. |
| `figures/figure_pyramid_loss_curves.png` | PNG (300 DPI) | Two-panel evaluation figure: Terminal loss proportion $\rho(D)$ (Panel A) and tier population/welfare distributions for $m=3, D=6$ (Panel B). |
| `scripts/pyramid_scheme_boundaries_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing all proofs, cascade tables, and figures. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Simulation & Generating Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_pyramid_boundaries.py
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

[← Back to Research Suite Overview](../../README.md)
