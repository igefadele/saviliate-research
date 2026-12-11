#!/usr/bin/env python3
"""
SAVILIATE Paper 11: Notebook Generator
=====================================
Generates the interactive Jupyter Notebook `church_governance_affiliate_models.ipynb`
demonstrating the ecclesiastical governance framework, bylaws models, and fiduciary audit flowcharts.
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
    cells.append(nbf.v4.new_markdown_cell("""# Affiliate Models for Faith-Based Digital Creators: An Ecclesiastical Governance Framework
## Institutional Fiduciary Stewardship, Model Bylaws & Non-Profit Law Compliance

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P11)  
**Domain:** Ecclesiastical Law, Non-Profit Governance, Church Administration, Fiduciary Ethics

This interactive notebook demonstrates the applied governance models, institutional risk matrices, and fiduciary audit workflows of **Paper 11**:
1. Analyzes the four foundational pillars of faith-based affiliate governance.
2. Formalizes statutory non-profit compliance under Nigerian CAMA 2020 Part F and US IRS Section 501(c)(3).
3. Demonstrates the fiduciary audit flowchart for commercial affiliate screening.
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

    # Governance Bylaws Matrix
    cells.append(nbf.v4.new_markdown_cell("""## 1. Church Governance Bylaws Compliance Matrix"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../data/church_governance_bylaws_matrix.csv"):
    df_metrics = pd.read_csv("../data/church_governance_bylaws_matrix.csv")
    print("=== CHURCH GOVERNANCE BYLAWS COMPLIANCE MATRIX ===")
    display(df_metrics)
else:
    print("[!] Run generate_governance_model_metrics.py first.")
"""))

    # Visualizations
    cells.append(nbf.v4.new_markdown_cell("""## 2. Visualizations: Governance Pillars & Fiduciary Audit Flowchart"""))

    cells.append(nbf.v4.new_code_cell("""from IPython.display import Image, display

for fig_name in ["../figures/figure_ecclesiastical_governance_pillars.png", "../figures/figure_fiduciary_audit_flow.png"]:
    if os.path.exists(fig_name):
        print(f"Displaying: {fig_name}")
        display(Image(fig_name))
"""))

    nb.cells = cells
    
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "church_governance_affiliate_models.ipynb"), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("[+] Successfully generated Jupyter notebook at church_governance_affiliate_models.ipynb")

if __name__ == "__main__":
    build_notebook()
