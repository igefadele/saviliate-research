# Trust, Agency, and Disclosure: A Systematic Literature Synthesis of Affiliate Consumer Protection in Emerging Digital Markets

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P8)  
**Focus Domain:** Consumer Protection Law, Behavioral Economics, Information Asymmetry, Social Commerce  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

Digital performance marketing relies heavily on social proof and decentralized commercial intermediation. When creators recommend products to peer audiences using undisclosed commission links, serious asymmetric information problems arise. This research package formalizes consumer welfare harms under George Akerlof's economics of information asymmetry and Friestad and Wright's Persuasion Knowledge Model (PKM), integrating the statutory requirements of Nigeria's Federal Competition and Consumer Protection Act (FCCPA 2018) and the US FTC Endorsement Guides.

### Key Theoretical & Numerical Invariants
- **Akerlof Lemons Dynamic in Social Commerce:**
  - Hidden commission links cause adverse selection: promoters are incentivized to endorse inferior products with high commission rates rather than superior goods.
  - Deceptive promotion leads to consumer trust erosion, driving average willingness-to-pay ($WTP$) down from $\$100.00$ to baseline scrap value ($\$20.00$).
- **The Persuasion Knowledge Model (PKM):**
  - Conspicuous disclosure (`#SponsoredAd`, `#AffiliateLink`) triggers cognitive defense schemas, protecting vulnerable consumers under low baseline digital literacy.
- **The Trust Paradox Resolution:**
  - Transparent disclosure does *not* eliminate purchase intent for authentic, high-quality products.
  - Deceptive creators experience severe audience churn (falling from $10,000$ to under $1,000$ active followers over repeated deception rounds), whereas compliant creators achieve stable compounding audience retention.
- **Tripartite Regulatory Co-Liability Architecture:**
  - Regulatory Authority (FCCPC) mandates standardized tagging and enforces civil sanctions.
  - Commercial Merchants bear strict joint liability for deceptive partner claims.
  - Tracking Gateways deploy automated OCR/NLP caption scrapers and freeze accrued commissions on undisclosed referrals.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_disclosure_pkm.py` | Python 3 | Simulation and vector figure generator script modeling WTP degradation, creator audience churn, and regulatory inspection. |
| `data/disclosure_pkm_simulation_metrics.csv` | CSV | Empirical dataset tracking WTP trajectories, audience retention, and trust differentials across 20 rounds. |
| `figures/figure_tripartite_disclosure_architecture.png` | PNG (300 DPI) | Publication-grade vector diagram of the tripartite co-liability compliance architecture. |
| `figures/figure_pkm_decision_flow.png` | PNG (300 DPI) | Cognitive PKM decision flowchart contrasting undisclosed vs conspicuously disclosed referral links. |
| `figures/figure_trust_erosion_and_welfare.png` | PNG (300 DPI) | Two-panel evaluation figure: (A) WTP degradation in lemons market vs (B) Long-run creator audience retention curves. |
| `scripts/consumer_protection_pkm_simulation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing all proofs, decision flows, and figures. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `citeproc` for document compilation.

### B. Re-running Simulation & Generating Figures
```bash
/Users/MrFIA/opt/anaconda3/bin/python3 scripts/simulate_disclosure_pkm.py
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
