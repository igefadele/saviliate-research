# Transaction Costs and Cross-Border Payout Friction in Sub-Saharan Digital Labor

## Macroeconomic Indicators of FX Spreads, Mobile Money, and Stablecoin Settlement

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P6)  
**Focus Domain:** Development Economics, Cross-Border Payments, Fintech, Labor Economics  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Digital platform labor and performance marketing offer African knowledge workers direct channels to monetize services within global export markets. However, the transmission of cross-border micro-payouts from overseas merchants to domestic workers suffers from acute financial friction. Traditional correspondent banking systems impose regressive fee wedges, parallel foreign exchange (FX) valuation haircuts, and extended settlement latencies that disproportionately penalize low-value transactions.

This research package decomposes the clearing wedge into explicit administrative fees, implicit currency conversion spreads, and opportunity costs of capital lockup across four payment rails:
1. **Legacy Wire (SWIFT):** $F_{\mathrm{fixed}} = \$25.00, \alpha = 1\%, \Delta t = 5\text{ days}, \delta_{\mathrm{fx}} = 15\%$.
2. **International Wallets (PayPal via Broker):** $F_{\mathrm{fixed}} = \$5.00, \alpha = 4.5\%, \Delta t = 3\text{ days}, \delta_{\mathrm{fx}} = 12\%$.
3. **Mobile Money Aggregator (Fintech S2S):** $F_{\mathrm{fixed}} = \$1.50, \alpha = 3\%, \Delta t = 1\text{ day}, \delta_{\mathrm{fx}} = 5\%$.
4. **Cryptographic Stablecoins (Layer-2 USDC):** $F_{\mathrm{fixed}} = \$0.10, \alpha = 0.5\%, \Delta t = 0.01\text{ days}, \delta_{\mathrm{fx}} = 0\%$.

### Key Theoretical & Numerical Invariants
- **Proposition 1 (Regressivity of Legacy Rail Friction):**
  - $\frac{\partial \Omega}{\partial V} = -\frac{F_{\mathrm{fixed}}}{V^2}(1 - \delta_{\mathrm{fx}}) < 0$ and $\frac{\partial^2 \Omega}{\partial V^2} > 0$.
  - Fixed fees create a steep hyperbolic penalty for micro-transactions ($V \le \$50$).
- **Effective Transaction Cost Wedge ($\Omega_k(V)$):**
  - At $V = \$20$: SWIFT is insolvent ($> 100\%$ lost); PayPal Broker loses $41.8\%$; Mobile Money loses $15.1\%$; Layer-2 Stablecoin loses only $1.0\%$.
  - At $V = \$50$: SWIFT loses $59.2\%$; PayPal Broker loses $24.7\%$; Mobile Money loses $10.9\%$; Stablecoin loses $0.7\%$.
  - At $V = \$100$: SWIFT loses $37.4\%$; PayPal Broker loses $18.9\%$; Mobile Money loses $9.4\%$; Stablecoin loses $0.6\%$.
- **Pareto Capital Lockup Elimination:**
  - Lowering minimum payout thresholds from $V_{\mathrm{min}} = \$100$ to $\$1$ completely liquidates the balance lockup probability $\mathbb{P}(\text{Lockup}) = 1 - (w_{\mathrm{min}}/V_{\mathrm{min}})^\gamma$ for low-volume youth micro-entrepreneurs.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_payout_costs.py` | Python 3 | Payout cost decomposition simulation script modeling cost curves, calibration matrices, and Pareto lockup curves. |
| `data/cross_border_payout_cost_metrics.csv` | CSV | Empirical dataset tracking effective cost wedges across 4 rails and transaction values $V \in [\$20, \$500]$. |
| `figures/figure_payment_routing_topologies.png` | PNG (300 DPI) | Architectural routing topologies across 4 clearing rails: SWIFT, PayPal, Mobile Money, and Layer-2 Stablecoins. |
| `figures/figure_cost_wedge_curves.png` | PNG (300 DPI) | Analytical cost wedge curves $\Omega_k(V)$ vs payout value $V$, illustrating hyperbolic fee decay. |
| `figures/figure_balance_lockup_probability.png` | PNG (300 DPI) | Pareto balance lockup probability across withdrawal thresholds $V_{\mathrm{min}} \in [\$1, \$100]$ and Pareto shape parameters $\gamma$. |
| `scripts/cross_border_payout_costs_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing all proofs, cost curves, and figures. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Simulation & Generating Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_payout_costs.py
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
