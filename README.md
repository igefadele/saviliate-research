# Ad-Fraud Detection, Attribution Modeling & Affiliate Economics Suite

This repository houses the public replication packages, empirical datasets, and simulation code for submission-ready papers in the **SAVILIATE** research series.

> **Project Scope:** Attribution Modeling, Fraud Prevention & Digital Economics  
> **Lead Researcher:** Ige Fadele (Saviliate / Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Submission-Ready Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **`paper1-synthetic-ad-fraud-benchmark`** | *Synthetic Ad-Fraud Benchmark and Multi-Vector Attack Taxonomy — A Synthetic Benchmark and Taxonomy for Affiliate Fraud Detection: Evaluating Classifiers Under the Zero-Ground-Truth Paradox* | Submission-Ready | [`./papers/paper1-synthetic-ad-fraud-benchmark`](./papers/paper1-synthetic-ad-fraud-benchmark) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-multitouch-attribution-ground-truth`** | *Counterfactual Multi-Touch Attribution in Affiliate Marketing — Resolving Heuristic Misallocation via Cooperative Game Theory and Markov Removal Effects* | Submission-Ready | [`./papers/paper2-multitouch-attribution-ground-truth`](./papers/paper2-multitouch-attribution-ground-truth) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-commission-contracts`** | *Optimal Commission Contracts Under Hidden Fraud: A Principal-Agent Analysis of Affiliate Programs — 2. Directory Contents & Artifact Inventory* | Submission-Ready | [`./papers/paper3-commission-contracts`](./papers/paper3-commission-contracts) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-affiliate-microentrepreneurship-nigeria`** | *Affiliate Marketing as Digital Youth Micro-Entrepreneurship in Nigeria — Structural Drivers, Frictions, and Policy Imperatives* | Submission-Ready | [`./papers/paper4-affiliate-microentrepreneurship-nigeria`](./papers/paper4-affiliate-microentrepreneurship-nigeria) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper5-multitier-pyramid-boundaries`** | *Multi-Tier Commission Structures vs. Pyramid-Scheme Boundaries — An Economic Mechanism Design and Regulatory Analysis* | Submission-Ready | [`./papers/paper5-multitier-pyramid-boundaries`](./papers/paper5-multitier-pyramid-boundaries) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper6-fx-transaction-costs-african-payouts`** | *Transaction Costs and Cross-Border Payout Friction in Sub-Saharan Digital Labor — Macroeconomic Indicators of FX Spreads, Mobile Money, and Stablecoin Settlement* | Submission-Ready | [`./papers/paper6-fx-transaction-costs-african-payouts`](./papers/paper6-fx-transaction-costs-african-payouts) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper7-affiliate-cac-sme-unit-economics`** | *Affiliate Marketing and Customer Acquisition Cost (CAC) — A Conceptual Unit-Economics Framework for Capital-Constrained SMEs* | Submission-Ready | [`./papers/paper7-affiliate-cac-sme-unit-economics`](./papers/paper7-affiliate-cac-sme-unit-economics) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper8-trust-disclosure-consumer-protection`** | *Trust, Agency, and Disclosure: A Systematic Literature Synthesis of Affiliate Consumer Protection in Emerging Digital Markets — 2. Directory Contents & Artifact Inventory* | Submission-Ready | [`./papers/paper8-trust-disclosure-consumer-protection`](./papers/paper8-trust-disclosure-consumer-protection) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper9-platform-labor-beyond-rideshare`** | *Digital Platform Labor Beyond Rideshare — A Comparative Conceptual Framework of Affiliate Marketing versus On-Demand Gig Work in Emerging Economies* | Submission-Ready | [`./papers/paper9-platform-labor-beyond-rideshare`](./papers/paper9-platform-labor-beyond-rideshare) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper10-faith-ethics-affiliate-persuasion`** | *The Ethics of Persuasion and Commission-Driven Promotion in Faith-Based and Non-Profit Ecosystems — A Theological and Moral Inquiry* | Submission-Ready | [`./papers/paper10-faith-ethics-affiliate-persuasion`](./papers/paper10-faith-ethics-affiliate-persuasion) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper11-church-governance-affiliate-models`** | *Affiliate Models for Faith-Based Digital Creators — An Ecclesiastical Governance Framework for Financial Integrity and Transparency* | Submission-Ready | [`./papers/paper11-church-governance-affiliate-models`](./papers/paper11-church-governance-affiliate-models) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper12-data-protection-affiliate-tracking-ndpa-gdpr`** | *Paper 12: Data Protection and Tracking in Affiliate Ad-Tech: Reconciling Cookie Deprecation, the Nigeria Data Protection Act (NDPA 2023), and the GDPR — Abstract Overview* | Submission-Ready | [`./papers/paper12-data-protection-affiliate-tracking-ndpa-gdpr`](./papers/paper12-data-protection-affiliate-tracking-ndpa-gdpr) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper13-threat-modeling-aml-payout-gateways`** | *Paper 13: Security Threat Modeling and AML/KYC Compliance for Automated Affiliate Payout Gateways — Abstract Overview* | Submission-Ready | [`./papers/paper13-threat-modeling-aml-payout-gateways`](./papers/paper13-threat-modeling-aml-payout-gateways) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
PUBLICATIONS/SAVILIATE/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-synthetic-ad-fraud-benchmark/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-multitouch-attribution-ground-truth/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-commission-contracts/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper4-affiliate-microentrepreneurship-nigeria/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper5-multitier-pyramid-boundaries/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper6-fx-transaction-costs-african-payouts/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper7-affiliate-cac-sme-unit-economics/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper8-trust-disclosure-consumer-protection/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper9-platform-labor-beyond-rideshare/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper10-faith-ethics-affiliate-persuasion/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper11-church-governance-affiliate-models/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper12-data-protection-affiliate-tracking-ndpa-gdpr/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper13-threat-modeling-aml-payout-gateways/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```

---

## Zenodo DOI Architecture

Each paper subfolder is released with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions.

To publish a specific paper package to Zenodo:
```bash
git tag paper1-synthetic-ad-fraud-benchmark-v1.0.0
git push origin paper1-synthetic-ad-fraud-benchmark-v1.0.0
```

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/saviliate.git
   cd saviliate
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper1-synthetic-ad-fraud-benchmark
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact dependencies, then execute the replication scripts directly.

---

## Citation

```bibtex
@misc{fadele2026_saviliate_suite,
  title={Ad-Fraud Detection, Attribution Modeling & Affiliate Economics Suite},
  author={Ige Fadele},
  year={2026},
  howpublished={\url{https://github.com/igefadele/saviliate}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
