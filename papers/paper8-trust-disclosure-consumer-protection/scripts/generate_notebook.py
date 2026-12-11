#!/usr/bin/env python3
"""
SAVILIATE Paper 8: Notebook Generator
====================================
Generates the interactive Jupyter Notebook `consumer_protection_pkm_simulation.ipynb`
demonstrating the Persuasion Knowledge Model (PKM) dynamics, Akerlof Lemons market simulations,
and tripartite disclosure enforcement architectures.
"""

import nbformat as nbf

def build_notebook():
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.9.0"
        }
    }
    
    cells = []
    
    # Title & Metadata
    cells.append(nbf.v4.new_markdown_cell("""# Consumer Protection, Information Asymmetry & Disclosure in Social Commerce
## Computational Evaluation of the Persuasion Knowledge Model (PKM) and FCCPA 2018 Enforcement

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P8)  
**Domain:** Consumer Protection Law, Behavioral Economics, Information Asymmetry, Social Commerce

This interactive notebook reproduces the empirical dynamics, cognitive decision trees, and regulatory simulations of **Paper 8**:
1. Deconstructs the tripartite co-liability architecture under FCCPA 2018 Sections 123 & 125.
2. Models the Persuasion Knowledge Model (PKM) activation under disclosed vs undisclosed commercial endorsements.
3. Simulates Akerlof Lemons dynamics: market willingness-to-pay (WTP) collapse vs long-term audience retention.
4. Generates publication-grade figures at 300 DPI.
"""))

    # Imports & Setup
    cells.append(nbf.v4.new_code_cell("""import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Styling setup
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#334155'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#CBD5E1'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.6

print("[+] Environment initialized successfully.")
"""))

    # Theoretical Background
    cells.append(nbf.v4.new_markdown_cell("""## 1. Information Asymmetry & The Persuasion Knowledge Model

When an affiliate conceals commission links, consumers treat the recommendation as an objective peer testimonial rather than a paid commercial endorsement.
- Under **Akerlof's (1970) Lemons Model**, hidden incentives degrade market equilibrium quality.
- Under **Friestad & Wright's (1994) Persuasion Knowledge Model (PKM)**, conspicuous disclosures (`#SponsoredAd`, `#AffiliateLink`) activate cognitive coping schemas.
"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../data/disclosure_pkm_simulation_metrics.csv"):
    df_metrics = pd.read_csv("../data/disclosure_pkm_simulation_metrics.csv")
    print("=== SUMMARY METRICS: TRUST & WTP DYNAMICS ===")
    display(df_metrics.head(10))
else:
    print("[!] Run simulate_disclosure_pkm.py first to generate metrics.")
"""))

    cells.append(nbf.v4.new_markdown_cell("""## 2. Visualizations: Architectures, Decision Flows & Welfare Curves"""))

    cells.append(nbf.v4.new_code_cell("""from IPython.display import Image, display

for fig_name in ["../figures/figure_tripartite_disclosure_architecture.png", "../figures/figure_pkm_decision_flow.png", "../figures/figure_trust_erosion_and_welfare.png"]:
    if os.path.exists(fig_name):
        print(f"Displaying: {fig_name}")
        display(Image(fig_name))
"""))

    nb.cells = cells
    
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "consumer_protection_pkm_simulation.ipynb"), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("[+] Successfully generated Jupyter notebook at consumer_protection_pkm_simulation.ipynb")

if __name__ == "__main__":
    build_notebook()
