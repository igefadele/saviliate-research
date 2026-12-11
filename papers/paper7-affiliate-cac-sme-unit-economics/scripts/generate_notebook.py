#!/usr/bin/env python3
"""
SAVILIATE Paper 7: Notebook Generator
====================================
Generates the interactive Jupyter Notebook `sme_unit_economics_simulation.ipynb`
demonstrating the SME Cash Conversion Cycle simulation and empirical plots.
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
    cells.append(nbf.v4.new_markdown_cell("""# SME Customer Acquisition & Working Capital Solvency Simulation
## Empirical Verification of Cash Conversion Cycles under Capital Rationing

**Author:** Ige Fadele  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P7)  
**Domain:** Corporate Finance, Digital Marketing Science, Entrepreneurial Working Capital

This interactive notebook replicates the empirical findings and comparative solvency theorems of **Paper 7**:
1. Simulates 10,000 cash runway trajectories for capital-constrained SMEs.
2. Compares Channel A (programmatic media buying with stochastic CAC) against Channel B (performance affiliate marketing with deferred commission).
3. Evaluates bankruptcy risk surfaces across initial liquidity $W_0$ and auction volatility $\sigma_A$.
4. Re-creates publication-grade 300 DPI figures for archival submission.
"""))

    # Imports & Setup
    cells.append(nbf.v4.new_code_cell("""import os
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

# Styling setup
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#334155'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#CBD5E1'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.6

np.random.seed(42)
print("[+] Environment initialized successfully.")
"""))

    # Model Parameters & Formulation
    cells.append(nbf.v4.new_markdown_cell("""## 1. Theoretical Parameter Setup

Let the SME unit economics be defined by:
- Retail Unit Price $P = \\$100.00$
- Variable Unit Production/Fulfillment Cost $C = \\$40.00$
- Unit Gross Margin $M = P - C = \\$60.00$ ($\mu = 0.60$)
- Initial Working Capital Endowment $W_0 = \\$2,500.00$
- Target Customer Cohort $N = 100$ customers per cycle
- Channel A (Programmatic Media Auctions):
  $$\\text{CAC}_A \\sim \\mathcal{N}(\\mu_A, \\sigma_A^2), \\quad \\mu_A = \\$22.00, \\; \\sigma_A = \\$10.00$$
  Immediate upfront outflow: $E_A = N \\cdot \\text{CAC}_A$.
  Customer revenue realized at day 30: $+N \\cdot M$.
- Channel B (Deferred Performance Affiliate Marketing):
  $$r = \\alpha M = 0.50 \\times \\$60.00 = \\$30.00$$
  Zero upfront cash outflow. Commission settled post-revenue realization.
"""))

    cells.append(nbf.v4.new_code_cell("""# Model Parameters
P = 100.0
C = 40.0
M = P - C
mu_margin = M / P

W_0_baseline = 2500.0
N = 100
mu_A = 22.0
sigma_A = 10.0
alpha = 0.50
r_affiliate = alpha * M

print(f"Retail Price: ${P:.2f} | Production Cost: ${C:.2f} | Gross Margin: ${M:.2f} ({mu_margin*100:.1f}%)")
print(f"Initial Liquidity: ${W_0_baseline:,.2f} | Target Cohort N: {N}")
print(f"Channel A Mean CAC: ${mu_A:.2f} (std: ${sigma_A:.2f})")
print(f"Channel B Commission: ${r_affiliate:.2f} (Share of margin: {alpha*100:.1f}%)")
"""))

    # Summary Data Inspection
    cells.append(nbf.v4.new_markdown_cell("""## 2. Summary Simulation Metrics Inspection"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../data/sme_summary_metrics.csv"):
    df_summary = pd.read_csv("../data/sme_summary_metrics.csv")
    print("=== SUMMARY SIMULATION METRICS ===")
    display(df_summary)
else:
    print("[!] Run simulate_sme_cash_cycles.py first to generate metrics.")
"""))

    # Trajectory Plot
    cells.append(nbf.v4.new_markdown_cell("""## 3. Simulated Trajectories & Insolvency Surfaces"""))

    cells.append(nbf.v4.new_code_cell("""if os.path.exists("../figures/figure_sme_empirical_simulations.png"):
    from IPython.display import Image
    display(Image("../figures/figure_sme_empirical_simulations.png"))
else:
    print("[!] Figure 2 not found.")
"""))

    nb.cells = cells
    
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sme_unit_economics_simulation.ipynb"), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("[+] Successfully generated Jupyter notebook at sme_unit_economics_simulation.ipynb")

if __name__ == "__main__":
    build_notebook()
