#!/usr/bin/env python3
"""
SAVILIATE Paper 9: Notebook Generator
====================================
Generates the interactive Jupyter Notebook `platform_labor_comparative_analysis.ipynb`
demonstrating the comparative sociological and institutional framework between
spatial gig work (rideshare) and asynchronous performance marketing.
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
    cells.append(nbf.v4.new_markdown_cell("""# Platform Labor Beyond Rideshare: A Comparative Conceptual Framework
## Algorithmic Dispatch vs. Algorithmic Attribution in Developing Economies

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P9)  
**Domain:** Sociology of Work, Labor Process Theory, Platform Capitalism, Industrial Relations

This interactive notebook demonstrates the comparative taxonomy, empirical risk profiles, and architectural models of **Paper 9**:
1. Contrasts *Algorithmic Dispatch* (real-time spatial supervision) with *Algorithmic Attribution* (retrospective outcome extraction).
2. Evaluates the debt-coercion dynamics of capital asset financing.
3. Documents the gendered participation inversion between spatial gig work and asynchronous digital promotion.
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

    # Comparative Taxonomy Dataset
    cells.append(nbf.v4.new_markdown_cell("""## 1. Platform Labor Taxonomy Metrics"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../data/platform_labor_taxonomy_metrics.csv"):
    df_metrics = pd.read_csv("../data/platform_labor_taxonomy_metrics.csv")
    print("=== PLATFORM LABOR COMPARATIVE TAXONOMY ===")
    display(df_metrics)
else:
    print("[!] Run generate_labor_comparative_metrics.py first.")
"""))

    # Architectural Visualizations
    cells.append(nbf.v4.new_markdown_cell("""## 2. Visualizations: Algorithmic Architectures & Precarity Radar"""))

    cells.append(nbf.v4.new_code_cell("""from IPython.display import Image, display

for fig_name in ["../figures/figure_dispatch_vs_attribution_labor.png", "../figures/figure_labor_risk_matrix.png"]:
    if os.path.exists(fig_name):
        print(f"Displaying: {fig_name}")
        display(Image(fig_name))
"""))

    nb.cells = cells
    
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "platform_labor_comparative_analysis.ipynb"), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("[+] Successfully generated Jupyter notebook at platform_labor_comparative_analysis.ipynb")

if __name__ == "__main__":
    build_notebook()
