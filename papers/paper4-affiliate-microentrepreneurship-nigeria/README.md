# Affiliate Marketing as Digital Youth Micro-Entrepreneurship in Nigeria

## Structural Drivers, Frictions, and Policy Imperatives

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P4)  
**Focus Domain:** Development Economics, Platform Labor, Financial Inclusion & Digital Policy  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Sub-Saharan Africa faces an acute youth employment deficit characterized by demographic expansion, educated underemployment, and informal labor volatility. While international development strategies emphasize digital labor as a vehicle for youth economic inclusion, mainstream scholarship focuses almost exclusively on ride-hailing and microwork platforms.

This study provides a literature and policy synthesis examining affiliate marketing as an asset-light pathway for youth micro-entrepreneurship in Nigeria, grounded in institutional data from the World Bank, Central Bank of Nigeria, GSMA, and EFInA.

### Key Numerical & Structural Invariants
- **Comparative Capital Requirements:**
  - Ride-hailing requires high debt-financed physical capital (vehicles, hire-purchase contracts) and exposes workers to street hazards and rapid asset depreciation.
  - Affiliate marketing requires zero vehicle collateral and zero debt, demanding only smartphone hardware, cellular connectivity, and human/social capital.
- **Mobile Broadband Burden Across African Economies:**
  - A 10GB cellular data basket consumes **15.1% of the monthly minimum wage in Nigeria** ($45 min wage vs $6.80 data), compared to 3.1% in South Africa and 7.4% in Ghana, severely exceeding the UN Broadband Commission target ($\le 2.0\%$).
  - Simulated 12-month micro-enterprise survival drops from **76.0% in South Africa** to **38.0% in Nigeria** and **22.0% in DR Congo** due to operational bandwidth cost exhaustion.
- **Identity Verification & Cross-Border Payment Gating:**
  - While 68% of Nigerian youth own an internet-capable smartphone, only 52% hold a registered BVN/NIN, 44% hold commercial bank accounts, and only **4.2% possess access to international USD payout rails** (PayPal/Wise/Stripe), creating a 90% exclusion cliff at the cross-border gateway.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_microenterprise_survival.py` | Python 3 | Simulation script modeling data tariff burden and 12-month survival curves across African economies. |
| `data/microenterprise_survival_metrics.csv` | CSV | Empirical dataset tracking data costs, minimum wage ratios, and simulated survival probabilities across 6 African markets. |
| `figures/figure_affiliate_microenterprise_pipeline.png` | PNG (300 DPI) | Publication-grade architecture diagram showing platform attribution, agent human capital, distribution channels, and clearing gates (replaces raw ASCII art). |
| `figures/figure_data_tariffs_vs_survival.png` | PNG (300 DPI) | Two-panel evaluation figure: 10GB data basket as % of minimum wage (Panel A) and 12-month survival curves (Panel B). |
| `figures/figure_identity_verification_funnel.png` | PNG (300 DPI) | Financial inclusion and identity verification funnel in Nigeria highlighting the 90% cross-border USD gatekeeping cliff. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, and `matplotlib`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Simulation & Generating Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_microenterprise_survival.py
```

```bash
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc \
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
```

---

[← Back to Research Suite Overview](../../README.md)
