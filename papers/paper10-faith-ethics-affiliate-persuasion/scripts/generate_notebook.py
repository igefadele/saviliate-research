#!/usr/bin/env python3
"""
SAVILIATE Paper 10: Notebook Generator
=====================================
Generates the interactive Jupyter Notebook `faith_ethics_affiliate_persuasion_analysis.ipynb`
demonstrating the theological ethics of commissioned persuasion, digital simony,
and the ecclesiastical funding spectrum.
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
    cells.append(nbf.v4.new_markdown_cell("""# The Ethics of Persuasion and Commission-Driven Promotion in Faith-Based Ecosystems
## Theological Ethics, Digital Simony & The Pastoral Stewardship Spectrum

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P10)  
**Domain:** Theological Ethics, Ecclesiology, Moral Philosophy, Digital Religion

This interactive computational and theological notebook demonstrates the normative frameworks, funding spectrums, and decision matrices of **Paper 10**:
1. Traces the theological boundary between sacred stewardship and *digital simony* (Acts 8:18-24).
2. Deconstructs the Pauline precedent of voluntary financial renunciation (1 Cor 9).
3. Evaluates the multi-dimensional taxonomy of ecclesiastical funding models.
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

    # Taxonomy Dataset
    cells.append(nbf.v4.new_markdown_cell("""## 1. Ecclesiastical Funding Ethics Taxonomy"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../data/ecclesiastical_funding_ethics_taxonomy.csv"):
    df_metrics = pd.read_csv("../data/ecclesiastical_funding_ethics_taxonomy.csv")
    print("=== ECCLESIASTICAL FUNDING ETHICS TAXONOMY ===")
    display(df_metrics)
else:
    print("[!] Run generate_ethical_framework_metrics.py first.")
"""))

    # Visualizations
    cells.append(nbf.v4.new_markdown_cell("""## 2. Visualizations: Funding Spectrums & Ministry Decision Matrix"""))

    cells.append(nbf.v4.new_code_cell("""from IPython.display import Image, display

for fig_name in ["../figures/figure_ecclesiastical_funding_spectrum.png", "../figures/figure_ministry_ethical_matrix.png"]:
    if os.path.exists(fig_name):
        print(f"Displaying: {fig_name}")
        display(Image(fig_name))
"""))

    nb.cells = cells
    
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faith_ethics_affiliate_persuasion_analysis.ipynb"), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("[+] Successfully generated Jupyter notebook at faith_ethics_affiliate_persuasion_analysis.ipynb")

if __name__ == "__main__":
    build_notebook()
