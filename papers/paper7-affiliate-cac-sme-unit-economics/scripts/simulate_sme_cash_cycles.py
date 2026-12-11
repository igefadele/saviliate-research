#!/usr/bin/env python3
"""
SAVILIATE Paper 7: SME Unit Economics & Cash Conversion Cycles Simulation
========================================================================
Monte Carlo simulation of customer acquisition cash flows under capital rationing:
Compares Channel A (Programmatic Media Auctions with stochastic CAC)
versus Channel B (Deferred Performance Affiliate Marketing).

Models:
  - Initial working capital endowment W_0
  - Target customer cohort N per period
  - Channel A: CAC_A ~ N(mu_A, sigma_A^2), upfront cash drain E_A = N * CAC_A,
               revenue realization at t = tau_A.
  - Channel B: deterministic commission r = alpha * M, zero upfront cash drain,
               settlement post-revenue realization.
  - 10,000 Monte Carlo runs tracking solvency, cash trajectories, and cumulative profit.

Outputs:
  - sme_cash_cycle_simulation_runs.csv
  - sme_summary_metrics.csv
  - figure_cash_conversion_cycle.png (300 DPI)
  - figure_sme_empirical_simulations.png (300 DPI, 4 panels)
"""

import os
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set publication style
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#334155'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#CBD5E1'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.6

np.random.seed(42)

def run_simulation():
    print("[*] Initializing SME Cash Conversion Cycle Monte Carlo Simulation...")
    
    # Baseline Parameters
    P = 100.0          # Retail price per unit
    C = 40.0           # Unit fulfillment and production cost
    M = P - C          # Gross unit profit margin ($60.00)
    mu_margin = M / P  # 0.60
    
    W_0_baseline = 2500.0  # Initial working capital ($2,500)
    N = 100                # Target cohort size per cycle
    mu_A = 22.0            # Mean programmatic CAC ($22.00)
    sigma_A = 10.0         # CAC auction standard deviation ($10.00)
    alpha = 0.50           # Affiliate commission share of margin (r = $30.00)
    r_affiliate = alpha * M
    
    num_cycles = 12        # 12 monthly cycles (1 year)
    num_simulations = 10000
    
    print(f"[*] Running {num_simulations:,} Monte Carlo simulations over {num_cycles} cycles...")
    
    # Store trajectories
    runs_data = []
    
    channel_A_cash = np.zeros((num_simulations, num_cycles + 1))
    channel_B_cash = np.zeros((num_simulations, num_cycles + 1))
    channel_A_solvent = np.ones((num_simulations, num_cycles + 1), dtype=bool)
    channel_B_solvent = np.ones((num_simulations, num_cycles + 1), dtype=bool)
    
    channel_A_cash[:, 0] = W_0_baseline
    channel_B_cash[:, 0] = W_0_baseline
    
    for sim in range(num_simulations):
        # Channel A simulation
        w_A = W_0_baseline
        is_solvent_A = True
        
        # Channel B simulation
        w_B = W_0_baseline
        is_solvent_B = True
        
        for t in range(1, num_cycles + 1):
            # Channel A
            if is_solvent_A:
                cac_a = np.random.normal(mu_A, sigma_A)
                cac_a = max(5.0, cac_a)  # Cost floor
                outflow_A = N * cac_a
                
                # Check intra-period solvency during upfront outlay
                if w_A - outflow_A <= 0:
                    is_solvent_A = False
                    w_A = 0.0
                else:
                    # Revenue realized at end of cycle
                    inflow_A = N * M
                    w_A = w_A - outflow_A + inflow_A
            channel_A_cash[sim, t] = w_A
            channel_A_solvent[sim, t] = is_solvent_A
            
            # Channel B
            if is_solvent_B:
                # No upfront marketing outflow!
                # Revenue inflow = N * M, affiliate commission payout = N * r_affiliate
                net_gain_B = N * (M - r_affiliate)
                w_B = w_B + net_gain_B
            channel_B_cash[sim, t] = w_B
            channel_B_solvent[sim, t] = is_solvent_B
            
        if sim < 1000:
            runs_data.append({
                "sim_id": sim,
                "W_0": W_0_baseline,
                "final_cash_A": w_A,
                "solvent_A": is_solvent_A,
                "final_cash_B": w_B,
                "solvent_B": is_solvent_B,
                "profit_A": w_A - W_0_baseline if is_solvent_A else -W_0_baseline,
                "profit_B": w_B - W_0_baseline
            })
            
    df_runs = pd.DataFrame(runs_data)
    df_runs.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "sme_cash_cycle_simulation_runs.csv"), index=False)
    print(f"[+] Saved sample runs to sme_cash_cycle_simulation_runs.csv ({len(df_runs)} rows)")
    
    # Calculate summary metrics
    bankrupt_rate_A = 1.0 - np.mean(channel_A_solvent[:, -1])
    bankrupt_rate_B = 1.0 - np.mean(channel_B_solvent[:, -1])
    
    median_final_A = np.median(channel_A_cash[:, -1])
    median_final_B = np.median(channel_B_cash[:, -1])
    
    p10_final_A = np.percentile(channel_A_cash[:, -1], 10)
    p90_final_A = np.percentile(channel_A_cash[:, -1], 90)
    p10_final_B = np.percentile(channel_B_cash[:, -1], 10)
    p90_final_B = np.percentile(channel_B_cash[:, -1], 90)
    
    # Parameter Grid for Insolvency Surface
    W0_grid = np.linspace(500, 5000, 25)
    sigma_grid = np.linspace(2, 25, 25)
    W0_mesh, sigma_mesh = np.meshgrid(W0_grid, sigma_grid)
    
    # Analytical Insolvency Probability: 1 - Phi((W_0/N - mu_A) / sigma_A)
    z_score = ((W0_mesh / N) - mu_A) / sigma_mesh
    prob_insolvency_analytical = 1.0 - stats.norm.cdf(z_score)
    
    summary_metrics = {
        "num_simulations": num_simulations,
        "num_cycles": num_cycles,
        "W_0_baseline": W_0_baseline,
        "cohort_size_N": N,
        "mean_cac_A": mu_A,
        "sigma_cac_A": sigma_A,
        "affiliate_commission_r": r_affiliate,
        "unit_margin_M": M,
        "bankrupt_rate_A": bankrupt_rate_A,
        "bankrupt_rate_B": bankrupt_rate_B,
        "median_final_cash_A": median_final_A,
        "median_final_cash_B": median_final_B,
        "p10_final_cash_A": p10_final_A,
        "p90_final_cash_A": p90_final_A,
        "p10_final_cash_B": p10_final_B,
        "p90_final_cash_B": p90_final_B
    }
    
    df_summary = pd.DataFrame([summary_metrics])
    df_summary.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "sme_summary_metrics.csv"), index=False)
    print(f"[+] Saved summary metrics to sme_summary_metrics.csv")
    print(f"    - Channel A Bankruptcy Rate: {bankrupt_rate_A*100:.2f}%")
    print(f"    - Channel B Bankruptcy Rate: {bankrupt_rate_B*100:.2f}%")
    print(f"    - Median Final Cash A: ${median_final_A:,.2f}")
    print(f"    - Median Final Cash B: ${median_final_B:,.2f}")

    # ==========================================
    # FIGURE 1: Cash Conversion Cycle Timeline
    # ==========================================
    print("[*] Generating Figure 1: Cash Conversion Cycle Timeline...")
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    
    # Timeline bar Channel A
    ax.barh(y=1.5, width=30, left=0, height=0.45, color='#FEE2E2', edgecolor='#EF4444', linewidth=1.5)
    ax.barh(y=1.5, width=15, left=30, height=0.45, color='#DCFCE7', edgecolor='#16A34A', linewidth=1.5)
    
    # Timeline bar Channel B
    ax.barh(y=0.5, width=30, left=0, height=0.45, color='#F1F5F9', edgecolor='#64748B', linewidth=1.5, linestyle='--')
    ax.barh(y=0.5, width=15, left=30, height=0.45, color='#DCFCE7', edgecolor='#16A34A', linewidth=1.5)
    ax.barh(y=0.5, width=10, left=45, height=0.45, color='#FEF3C7', edgecolor='#D97706', linewidth=1.5)
    
    # Outflow markers Channel A
    ax.annotate("Day 0: Cash Drain E_A = N * CAC_A\n(Immediate Working Capital Risk)", 
                xy=(0, 1.75), xytext=(2, 2.15),
                arrowprops=dict(facecolor='#DC2626', shrink=0.05, width=1.5, headwidth=7),
                fontsize=9, fontweight='bold', color='#991B1B')
    
    ax.annotate("Day 30: Customer Cash Inflow (+N*P)\nProduction Cost Cleared (-N*C)", 
                xy=(30, 1.75), xytext=(22, 2.5),
                arrowprops=dict(facecolor='#16A34A', shrink=0.05, width=1.5, headwidth=7),
                fontsize=9, fontweight='bold', color='#166534')
    
    # Outflow markers Channel B
    ax.annotate("Day 0: Zero Cash Outflow!\nAffiliate Absorbs Traffic Cost", 
                xy=(0, 0.25), xytext=(2, -0.2),
                arrowprops=dict(facecolor='#2563EB', shrink=0.05, width=1.5, headwidth=7),
                fontsize=9, fontweight='bold', color='#1E40AF')
    
    ax.annotate("Day 30: Customer Inflow (+N*P)\nImmediate Working Capital Replenished", 
                xy=(30, 0.25), xytext=(18, -0.6),
                arrowprops=dict(facecolor='#16A34A', shrink=0.05, width=1.5, headwidth=7),
                fontsize=9, fontweight='bold', color='#166534')

    ax.annotate("Day 45: Deferred Commission Settled\nOut of Realized Cash (-N*r)", 
                xy=(45, 0.25), xytext=(40, -0.2),
                arrowprops=dict(facecolor='#D97706', shrink=0.05, width=1.5, headwidth=7),
                fontsize=9, fontweight='bold', color='#B45309')

    # Formatting
    ax.set_yticks([0.5, 1.5])
    ax.set_yticklabels(["Channel B:\nPerformance Affiliate\n(Deferred Settlement)", 
                        "Channel A:\nProgrammatic Media\n(Upfront Cash Drain)"], fontsize=10, fontweight='bold')
    ax.set_xlabel("Operational Days in Transaction Cycle", fontsize=11, fontweight='bold')
    ax.set_xlim(-5, 65)
    ax.set_ylim(-0.8, 2.9)
    ax.set_title("Cash Conversion Cycle Comparison: Upfront Media Buying vs. Performance Affiliate Marketing", 
                 fontsize=12, fontweight='bold', pad=15)
    
    # Annotate cash deficit zone
    ax.text(15, 1.5, "Cash Deficit & Bankruptcy Exposure Window\n(Delta W_0 < 0)", 
            ha='center', va='center', fontsize=9, fontweight='bold', color='#991B1B')
    ax.text(15, 0.5, "Risk-Free Baseline\n(W_t = W_0, Zero Exposure)", 
            ha='center', va='center', fontsize=9, fontweight='bold', color='#475569')

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_cash_conversion_cycle.png"), dpi=300)
    plt.close()
    print("[+] Generated figure_cash_conversion_cycle.png")

    # ==========================================
    # FIGURE 2: 4-Panel Empirical Simulation Plot
    # ==========================================
    print("[*] Generating Figure 2: 4-Panel Empirical Simulation Plot...")
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), dpi=300)
    
    cycles_arr = np.arange(num_cycles + 1)
    
    # Panel A: Cash Runway Trajectories Over Time
    ax_a = axes[0, 0]
    # Sample trajectories
    for i in range(25):
        if channel_A_solvent[i, -1]:
            ax_a.plot(cycles_arr, channel_A_cash[i, :], color='#EF4444', alpha=0.15, linewidth=1)
        else:
            # Bankrupt
            ax_a.plot(cycles_arr, channel_A_cash[i, :], color='#991B1B', alpha=0.3, linewidth=1.2, linestyle=':')
            
    # Medians and percentiles
    median_A = np.median(channel_A_cash, axis=0)
    p10_A = np.percentile(channel_A_cash, 10, axis=0)
    p90_A = np.percentile(channel_A_cash, 90, axis=0)
    
    median_B = np.median(channel_B_cash, axis=0)
    
    ax_a.plot(cycles_arr, median_A, color='#DC2626', linewidth=2.5, label='Channel A (Programmatic Median)')
    ax_a.fill_between(cycles_arr, p10_A, p90_A, color='#FCA5A5', alpha=0.25, label='Channel A (10th-90th Pct)')
    ax_a.plot(cycles_arr, median_B, color='#16A34A', linewidth=2.5, linestyle='--', label='Channel B (Affiliate Deterministic)')
    ax_a.axhline(0, color='black', linestyle='-', linewidth=1.2)
    
    ax_a.set_title("(A) Working Capital Trajectories ($W_t$)", fontsize=11, fontweight='bold')
    ax_a.set_xlabel("Operating Cycle (Months)", fontsize=10)
    ax_a.set_ylabel("Working Capital Balance ($USD)", fontsize=10)
    ax_a.legend(loc='upper left', fontsize=8)
    ax_a.grid(True)
    
    # Panel B: Insolvency Probability Surface / Curves
    ax_b = axes[0, 1]
    sigmas_to_plot = [5.0, 10.0, 15.0, 20.0]
    colors = ['#1E3A8A', '#2563EB', '#D97706', '#DC2626']
    
    w0_sweep = np.linspace(1000, 3500, 100)
    for sig, col in zip(sigmas_to_plot, colors):
        z = ((w0_sweep / N) - mu_A) / sig
        prob_ins = 1.0 - stats.norm.cdf(z)
        ax_b.plot(w0_sweep, prob_ins * 100, label=f"sigma_A = ${sig:.0f}", color=col, linewidth=2)
        
    ax_b.axvline(W_0_baseline, color='gray', linestyle=':', label=f"Baseline W_0 = ${W_0_baseline:.0f}")
    ax_b.set_title("(B) Insolvency Probability vs Initial Liquidity $W_0$", fontsize=11, fontweight='bold')
    ax_b.set_xlabel("Initial Working Capital $W_0$ ($USD)", fontsize=10)
    ax_b.set_ylabel("Insolvency Probability (%)", fontsize=10)
    ax_b.legend(loc='upper right', fontsize=8)
    ax_b.grid(True)
    
    # Panel C: Long-Run Cumulative Profit Distribution
    ax_c = axes[1, 0]
    final_profits_A = [runs_data[i]["profit_A"] for i in range(len(runs_data))]
    final_profits_B = [runs_data[i]["profit_B"] for i in range(len(runs_data))]
    
    bins = np.linspace(-3000, 60000, 40)
    ax_c.hist(final_profits_A, bins=bins, alpha=0.6, color='#EF4444', label=f'Channel A (Bankruptcy: {bankrupt_rate_A*100:.1f}%)', edgecolor='black')
    ax_c.hist(final_profits_B, bins=bins, alpha=0.6, color='#16A34A', label='Channel B (Zero Bankruptcy)', edgecolor='black')
    ax_c.axvline(0, color='black', linestyle='--', linewidth=1.2)
    
    ax_c.set_title("(C) 12-Month Net Profit Distribution ($USD)", fontsize=11, fontweight='bold')
    ax_c.set_xlabel("Cumulative Net Profit ($USD)", fontsize=10)
    ax_c.set_ylabel("Frequency (Simulation Runs)", fontsize=10)
    ax_c.legend(loc='upper right', fontsize=8)
    ax_c.grid(True)
    
    # Panel D: Liquidity Buffer Threshold Boundaries
    ax_d = axes[1, 1]
    lambda_buf = np.linspace(0.5, 4.0, 100)
    # Mapping lambda_buf to bankruptcy probability:
    # W_0 / N = lambda_buf * mu_A -> z = (lambda_buf - 1) * mu_A / sigma_A
    for sig, col in zip([6.0, 10.0, 14.0], ['#1E3A8A', '#2563EB', '#DC2626']):
        z_b = (lambda_buf - 1.0) * mu_A / sig
        p_fail = (1.0 - stats.norm.cdf(z_b)) * 100
        ax_d.plot(lambda_buf, p_fail, label=f"sigma_A = ${sig:.0f}", color=col, linewidth=2)
        
    ax_d.axvspan(0.5, 1.5, color='#FEE2E2', alpha=0.5, label='High Danger: Affiliate-First')
    ax_d.axvspan(1.5, 2.5, color='#FEF3C7', alpha=0.5, label='Transition: Hybrid Strategy')
    ax_d.axvspan(2.5, 4.0, color='#DCFCE7', alpha=0.5, label='Safe: Programmatic-Ready')
    
    ax_d.set_title("(D) Liquidity Buffer Ratio (lambda_buf) Decision Zones", fontsize=11, fontweight='bold')
    ax_d.set_xlabel("Liquidity Buffer Ratio: lambda_buf = W_0 / (mu_A * N)", fontsize=10)
    ax_d.set_ylabel("Insolvency Risk (%)", fontsize=10)
    ax_d.legend(loc='upper right', fontsize=8)
    ax_d.grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_sme_empirical_simulations.png"), dpi=300)
    plt.close()
    print("[+] Generated figure_sme_empirical_simulations.png")

if __name__ == "__main__":
    run_simulation()
