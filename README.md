# Digital Platforms Economics and Financial Inclusion in Emerging Markets

This repository houses the public replication packages, empirical datasets, and simulation code for published and submitted papers in this research theme.

> **Theme Scope:** Platform Incentives, Money Flows, and Financial Inclusion in Emerging Markets  
> **Lead Researcher:** Ige Amos Fadele  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-multitouch-attribution-ground-truth`** | *Counterfactual Multi-Touch Attribution in Affiliate Marketing: Resolving Heuristic Misallocation via Cooperative Game Theory and Markov Removal Effects* | [`./papers/paper1-multitouch-attribution-ground-truth`](./papers/paper1-multitouch-attribution-ground-truth) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-commission-contracts`** | *Optimal Commission Contracts Under Hidden Fraud: A Principal-Agent Analysis of Affiliate Programs* | [`./papers/paper2-commission-contracts`](./papers/paper2-commission-contracts) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-affiliate-microentrepreneurship-nigeria`** | *Affiliate Marketing as a Micro-Entrepreneurship Pathway for Nigerian Youth: A Literature and Policy Synthesis* | [`./papers/paper3-affiliate-microentrepreneurship-nigeria`](./papers/paper3-affiliate-microentrepreneurship-nigeria) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-multitier-pyramid-boundaries`** | *Multi-Tier Commission Structures vs. Pyramid-Scheme Boundaries: An Economic Mechanism Design and Regulatory Analysis* | [`./papers/paper4-multitier-pyramid-boundaries`](./papers/paper4-multitier-pyramid-boundaries) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper5-fx-transaction-costs-african-payouts`** | *Transaction Costs and Cross-Border Payout Friction in Sub-Saharan Digital Labor: Macroeconomic Indicators of FX Spreads, Mobile Money, and Stablecoin Settlement* | [`./papers/paper5-fx-transaction-costs-african-payouts`](./papers/paper5-fx-transaction-costs-african-payouts) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper6-affiliate-cac-sme-unit-economics`** | *Affiliate Marketing and Customer Acquisition Cost (CAC): A Conceptual Unit-Economics Framework for Capital-Constrained SMEs* | [`./papers/paper6-affiliate-cac-sme-unit-economics`](./papers/paper6-affiliate-cac-sme-unit-economics) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper7-trust-disclosure-consumer-protection`** | *Trust, Agency, and Disclosure: A Systematic Literature Synthesis of Affiliate Consumer Protection in Emerging Digital Markets* | [`./papers/paper7-trust-disclosure-consumer-protection`](./papers/paper7-trust-disclosure-consumer-protection) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper8-platform-labor-beyond-rideshare`** | *Digital Platform Labor Beyond Rideshare: A Comparative Conceptual Framework of Affiliate Marketing versus On-Demand Gig Work in Emerging Economies* | [`./papers/paper8-platform-labor-beyond-rideshare`](./papers/paper8-platform-labor-beyond-rideshare) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper9-telemetry-credit-underwriting`** | *Lending Against Operational Telemetry: Algorithmic Working Capital Underwriting for Fragmented Private Healthcare Providers* | [`./papers/paper9-telemetry-credit-underwriting`](./papers/paper9-telemetry-credit-underwriting) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper10-micro-health-insurance-informal-labor`** | *Micro-Health Insurance for Informal Labor: Actuarial Viability of High-Frequency Micro-Premiums in High-Out-of-Pocket Health Markets* | [`./papers/paper10-micro-health-insurance-informal-labor`](./papers/paper10-micro-health-insurance-informal-labor) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
economics-research/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-multitouch-attribution-ground-truth/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-commission-contracts/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-affiliate-microentrepreneurship-nigeria/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper4-multitier-pyramid-boundaries/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper5-fx-transaction-costs-african-payouts/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper6-affiliate-cac-sme-unit-economics/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper7-trust-disclosure-consumer-protection/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper8-platform-labor-beyond-rideshare/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper9-telemetry-credit-underwriting/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper10-micro-health-insurance-informal-labor/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```
