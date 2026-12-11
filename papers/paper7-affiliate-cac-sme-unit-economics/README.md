# Affiliate Marketing and Customer Acquisition Cost (CAC)

## A Conceptual Unit-Economics Framework for Capital-Constrained SMEs

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P7)  
**Focus Domain:** Corporate Finance, Digital Marketing Science, Entrepreneurial Working Capital  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Small and medium-sized enterprises (SMEs) in emerging digital economies face severe working capital constraints and high financing costs. When deploying digital customer acquisition strategies, small enterprise founders must choose between two distinct economic mechanisms:
1. **Upfront Programmatic Media Auctions (Channel A):** Stochastic CAC $\sim \mathcal{N}(\mu_A, \sigma_A^2)$ with immediate cash drain $E_A = N \cdot \text{CAC}_A$ and delayed revenue realization ($\tau_A \ge 30$ days).
2. **Deferred Performance Affiliate Marketing (Channel B):** Contractual commission $r = \alpha M$ paid strictly post-revenue realization, yielding zero upfront cash depletion.

### Key Theoretical & Numerical Invariants
- **Theorem 1 (Programmatic Insolvency Threshold):**
  - $\mathbb{P}(\text{Insolvency}_A) = 1 - \Phi\left( \frac{W_0/N - \mu_A}{\sigma_A} \right)$.
  - In a 12-cycle simulation with baseline liquidity $W_0 = \$2,500, N = 100, \mu_A = \$22, \sigma_A = \$10$, Channel A inflicts a **$37.63\%$ bankruptcy rate**.
- **Theorem 2 (Affiliate Solvency Invariance):**
  - $\mathbb{P}(\text{Insolvency}_B) \equiv 0.00\%$ for all $W_0 > 0$ and $N \ge 1$ whenever $r < M$.
  - Performance marketing functions as a non-dilutive synthetic working capital facility.
- **Empirical Simulation Metrics (10,000 Monte Carlo Runs):**
  - Survival Rate: Channel A = $62.37\%$ vs Channel B = $100.00\%$.
  - Median Final Cash: Channel A = $\$45,744.08$ vs Channel B = $\$38,500.00$.
  - 10th Percentile Cash: Channel A = $\$0.00$ (Insolvent) vs Channel B = $\$38,500.00$.
- **Managerial Decision Thresholds:**
  - $\lambda_{\mathrm{buf}} = W_0 / (\mu_A N_{\mathrm{min}}) < 1.5$: Affiliate-First strategy.
  - $1.5 \le \lambda_{\mathrm{buf}} < 2.5$: Hybrid allocation strategy.
  - $\lambda_{\mathrm{buf}} \ge 2.5$: Auction-First strategy.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_sme_cash_cycles.py` | Python 3 | Monte Carlo simulation script executing 10,000 firm trajectories across 12 cycles. |
| `data/sme_cash_cycle_simulation_runs.csv` | CSV | Raw row-level run log tracking individual firm outcomes and cash balances. |
| `data/sme_summary_metrics.csv` | CSV | Summary evaluation metrics documenting bankruptcy rates and cash percentiles. |
| `figures/figure_cash_conversion_cycle.png` | PNG (300 DPI) | Cash Conversion Cycle timeline comparing upfront media cash drain vs deferred affiliate settlement. |
| `figures/figure_sme_empirical_simulations.png` | PNG (300 DPI) | Four-panel empirical simulation figure: (A) Cash trajectories, (B) Insolvency surface, (C) Profit distributions, (D) Decision zones. |
| `scripts/sme_unit_economics_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing all proofs, trajectories, and figures. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `scipy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Simulation & Generating Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_sme_cash_cycles.py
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
