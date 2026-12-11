# Optimal Commission Contracts Under Hidden Fraud: A Principal-Agent Analysis of Affiliate Programs

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P3)  
**Focus Domain:** Contract Theory, Moral Hazard, Ad-Fraud Deterrence & Mechanism Design  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Affiliate marketing programs compensate independent promoters with performance commissions based on recorded customer conversions. Because conversion signals are imperfectly observable and prone to manipulation, affiliates divide their resources between genuine promotional effort and synthetic conversion fraud (such as cookie stuffing, self-referrals, and automated lead generation).

This research package formalizes the vendor's contract design problem within a principal-agent framework subject to agent limited liability, endogenous fraud generation, imperfect signal verification, and payout withholding.

### Key Numerical Findings (Exact Invariants)
- **Second-Best Benchmark (Fraud-Free):**
  - Optimal piece rate: $r_{FB}^* = \frac{m}{2} = 0.5000$.
  - Authentic effort: $e_{FB}^* = \frac{m}{2k} = 0.5000$.
  - Vendor profit: $\Pi_{FB}^* = \frac{m^2}{4k} = 0.2500$ (with first-best full surplus $\Pi_{FB} = 0.5000$).
- **Unconstrained Flat Contracts Without Escrow ($\lambda = 0$):**
  - At detection recall $d = 0.00$: $r^* = 0.1667$, authentic effort $e^* = 0.1667$, fraud intensity $f^* = 0.3333$, vendor profit $\Pi_{flat} = 0.0833$.
  - At detection recall $d = 0.50$: $r^* = 0.3344$, $e^* = 0.3344$, $f^* = 0.3344$, $\Pi_{flat} = 0.1672$.
  - At detection recall $d = 0.80$: $r^* = 0.4622$, $e^* = 0.4622$, $f^* = 0.1849$, $\Pi_{flat} = 0.2311$.
- **Two-Tier Quota-Bonus Rent Extraction:**
  - At $d = 0.00$: $\Pi_{tier} = 0.1717$ (profit ratio $\approx 2.06\times$).
  - At $d = 0.50$: $\Pi_{tier} = 0.3377$ (profit ratio $\approx 2.02\times$).
  - At $d = 0.80$: $\Pi_{tier} = 0.4613$ (profit ratio $\approx 2.00\times$, recovering 92.3% of the first-best surplus).
- **The Becker Deterrence Boundary:**
  - Complete fraud deterrence ($f^* = 0$) is achieved whenever escrow withholding satisfies $\lambda \ge \frac{1 - d}{d} r^*$.
  - At $d = 0.50$, required collateral is $\lambda^* = 0.3344$. At $d = 0.80$, required collateral drops to $\lambda^* = 0.1155$.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_commission_contracts.py` | Python 3 | Executable comparative statics simulator and figure generator. |
| `data/commission_contract_simulation_metrics.csv` | CSV | Analytical evaluation grid across 200 detection recall levels ($d \in [0.0, 0.98]$). |
| `figures/figure_contract_information_flow.png` | PNG (300 DPI) | Publication-grade architecture diagram showing timing of moves, information asymmetry, and verification signal flow. |
| `figures/figure_contract_comparative_statics.png` | PNG (300 DPI) | 3-panel comparative statics: (A) Optimal parameters ($r^*, e^*, f^*$), (B) Becker deterrence boundary, (C) Marginal value of detection. |
| `figures/figure_tiered_vs_flat_profits.png` | PNG (300 DPI) | Vendor profit comparison between unconstrained flat contracts and optimized two-tier quota-bonus schedules. |
| `scripts/commission_contracts_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing all comparative statics and figures. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Comparative Statics & Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_commission_contracts.py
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
