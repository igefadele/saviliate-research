#!/usr/bin/env python3
"""
Simulation and Figure Generator for SAVILIATE Paper 6:
Transaction Costs and Cross-Border Payout Friction in Sub-Saharan Digital Labor:
Macroeconomic Indicators of FX Spreads, Mobile Money, and Stablecoin Settlement

Produces:
1. figure_payment_routing_topologies.png (4-rail routing topologies: SWIFT vs PayPal vs MoMo vs Stablecoin)
2. figure_cost_wedge_curves.png (Effective transaction cost wedge curves Omega(V) vs payout value V)
3. figure_balance_lockup_probability.png (Pareto earnings distribution and withdrawal lockup probability)
4. cross_border_payout_cost_metrics.csv
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def run_simulation():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    
    print("[*] Running Paper 6 payout transaction cost simulation...")
    
    # Model parameters for each rail
    # F_fixed (USD), alpha_pct, delta_t (days), delta_fx
    rails = {
        "Legacy SWIFT Wire":          {"F": 25.0, "alpha": 0.010, "dt": 5.0,  "dfx": 0.15},
        "Global Wallet (P2P Broker)": {"F": 5.0,  "alpha": 0.045, "dt": 3.0,  "dfx": 0.12},
        "Mobile Money Aggregator":    {"F": 1.5,  "alpha": 0.030, "dt": 1.0,  "dfx": 0.05},
        "Cryptographic Stablecoin":   {"F": 0.10, "alpha": 0.005, "dt": 0.01, "dfx": 0.00}
    }
    rho = 0.40 # Worker annualized shadow interest rate
    
    # -------------------------------------------------------------
    # 1. Evaluate Cost Wedge Across Payout Values V
    # -------------------------------------------------------------
    v_values = [20.0, 50.0, 100.0, 250.0, 500.0]
    grid_v = np.linspace(15.0, 500.0, 200)
    
    records = []
    
    for v in v_values:
        for r_name, p in rails.items():
            if v <= p["F"]:
                omega = 1.05 # Insolvent / > 100%
            else:
                omega = 1.0 - (1.0 - p["F"]/v - p["alpha"]) * (1.0 - p["dfx"]) + (rho * p["dt"] / 365.0)
            
            records.append({
                "payout_value_usd": v,
                "clearing_rail": r_name,
                "fixed_fee_usd": p["F"],
                "variable_fee_pct": p["alpha"] * 100.0,
                "fx_haircut_pct": p["dfx"] * 100.0,
                "settlement_latency_days": p["dt"],
                "effective_cost_wedge_pct": round(float(omega * 100.0), 2)
            })
            
    df_metrics = pd.DataFrame(records)
    csv_path = os.path.join(os.path.dirname(output_dir), "data", "cross_border_payout_cost_metrics.csv")
    df_metrics.to_csv(csv_path, index=False)
    print(f"[+] Exported cross-border payout cost metrics to {csv_path}")

    # Display Table 1 verification
    print("\n--- Table 1 Calibration Check ---")
    piv = df_metrics.pivot(index="payout_value_usd", columns="clearing_rail", values="effective_cost_wedge_pct")
    print(piv)

    # -------------------------------------------------------------
    # 2. Publication-Grade Figures (300 DPI)
    # -------------------------------------------------------------
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Helvetica", "Arial"]
    
    c_blue = "#1E3A8A"
    c_teal = "#0D9488"
    c_coral = "#E11D48"
    c_amber = "#D97706"
    c_purple = "#7C3AED"
    c_gray = "#64748B"

    # -------------------------------------------------------------
    # Figure 1: Payment Routing Topologies
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(13, 7.5), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    
    ax.text(50, 96, "Cross-Border Payout Clearing Topologies for Sub-Saharan Digital Labor",
            ha="center", va="center", fontsize=13, fontweight="bold", color="#0F172A")
    ax.text(50, 91, "Comparative Architecture of Intermediary Tiers, Currency Conversions, and Latency Hops",
            ha="center", va="center", fontsize=9.5, style="italic", color="#475569")
            
    b_swift = dict(boxstyle="square,pad=0.6", facecolor="#FEF2F2", edgecolor=c_coral, linewidth=1.5)
    b_wallet = dict(boxstyle="square,pad=0.6", facecolor="#FFFBEB", edgecolor=c_amber, linewidth=1.5)
    b_momo = dict(boxstyle="square,pad=0.6", facecolor="#EFF6FF", edgecolor=c_blue, linewidth=1.5)
    b_crypto = dict(boxstyle="square,pad=0.6", facecolor="#F0FDF4", edgecolor=c_teal, linewidth=1.5)
    
    # Rail 1: SWIFT
    ax.text(50, 78, "RAIL 1: LEGACY SWIFT CORRESPONDENT BANKING\n"
                    "Merchant Bank (US)  --->  US Correspondent Bank (Fee $15)  --->  Local Correspondent (Fee $10)  --->  Domestic Bank (Official FX Haircut 15%)\n"
                    "• Latency: 3-7 Days  |  Fixed Friction: $25.00  |  Effective Cost Wedge on $50 Payout: 59.2%",
            ha="center", va="center", fontsize=8.8, bbox=b_swift)
            
    # Rail 2: Closed-Loop Wallet
    ax.text(50, 58, "RAIL 2: CLOSED-LOOP FINTECH WALLET (PayPal / P2P Currency Broker)\n"
                    "Merchant PayPal  --->  Intermediary Offshore Wallet  --->  P2P Currency Broker  --->  Domestic Naira Transfer (P2P Spread 12%)\n"
                    "• Latency: 2-4 Days  |  Fixed Friction: $5.00 + 4.5%  |  Effective Cost Wedge on $50 Payout: 24.7%",
            ha="center", va="center", fontsize=8.8, bbox=b_wallet)
            
    # Rail 3: Mobile Money Aggregator
    ax.text(50, 38, "RAIL 3: FINTECH MOBILE MONEY AGGREGATOR (Flutterwave / Paystack S2S)\n"
                    "Merchant Gateway  --->  African Payment Aggregator API  --->  Domestic Mobile Money Operator (MTN / Airtel / NIP)\n"
                    "• Latency: 1 Day  |  Fixed Friction: $1.50 + 3.0%  |  Effective Cost Wedge on $50 Payout: 10.9%",
            ha="center", va="center", fontsize=8.8, bbox=b_momo)
            
    # Rail 4: Cryptographic Stablecoin
    ax.text(50, 18, "RAIL 4: LAYER-2 FIAT-BACKED CRYPTOGRAPHIC STABLECOIN (USDC / USDT)\n"
                    "Merchant Smart Contract  --->  Decentralized L2 Blockchain  --->  Non-Custodial Wallet  --->  Direct Local P2P Cashout at Market Parity\n"
                    "• Latency: < 1 Minute  |  Fixed Friction: $0.10 + 0.5%  |  Effective Cost Wedge on $50 Payout: 0.7%",
            ha="center", va="center", fontsize=8.8, bbox=b_crypto)
            
    fig1_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_payment_routing_topologies.png")
    plt.savefig(fig1_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 1 to {fig1_path}")

    # -------------------------------------------------------------
    # Figure 2: Effective Cost Wedge Curves Omega(V) vs Payout Value
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    
    color_dict = {
        "Legacy SWIFT Wire": c_coral,
        "Global Wallet (P2P Broker)": c_amber,
        "Mobile Money Aggregator": c_blue,
        "Cryptographic Stablecoin": c_teal
    }
    
    for r_name, p in rails.items():
        curve = []
        for v in grid_v:
            if v <= p["F"]:
                w = 1.05
            else:
                w = 1.0 - (1.0 - p["F"]/v - p["alpha"]) * (1.0 - p["dfx"]) + (rho * p["dt"] / 365.0)
            curve.append(w * 100.0)
        ax.plot(grid_v, curve, label=r_name, color=color_dict[r_name], linewidth=2.4)
        
    ax.set_title("Effective Transaction Cost Wedge $\\Omega(V)$ Across Payout Values ($V$)", fontsize=11, fontweight="bold", pad=12)
    ax.set_xlabel("Gross Payout Value $V$ (USD)", fontsize=10)
    ax.set_ylabel("Total Transaction Cost Wedge (%)", fontsize=10)
    ax.set_ylim(0, 75)
    ax.set_xlim(15, 500)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(fontsize=9.5, loc="upper right")
    
    # Annotate critical micro-payout zone
    ax.axvspan(15, 50, color=c_coral, alpha=0.08)
    ax.text(32, 65, "Acute Micro-Payout Penalty Zone\n($V < $50: SWIFT extracts 59%-100%)",
            fontsize=9, fontweight="bold", color=c_coral, ha="center")
            
    fig2_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_cost_wedge_curves.png")
    plt.tight_layout()
    plt.savefig(fig2_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 2 to {fig2_path}")

    # -------------------------------------------------------------
    # Figure 3: Pareto Balance Lockup Probability
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
    
    gamma = 1.25 # Pareto inequality parameter for micro-gig worker earnings
    w_min = 5.0  # Minimum earnings floor
    v_thresh_grid = np.linspace(5.0, 100.0, 100)
    
    lockup_prob = (1.0 - (w_min / v_thresh_grid)**gamma) * 100.0
    
    ax.plot(v_thresh_grid, lockup_prob, color=c_purple, linewidth=2.5, label=r"$\mathbb{P}(\mathrm{Lockup}) = 1 - (w_{\mathrm{min}} / V_{\mathrm{min}})^\gamma$")
    ax.set_title("Worker Balance Lockup Probability Under Minimum Withdrawal Thresholds", fontsize=11, fontweight="bold", pad=12)
    ax.set_xlabel("Platform Minimum Payout Threshold $V_{\mathrm{min}}$ (USD)", fontsize=10)
    ax.set_ylabel("Probability of Balance Lockup (%)", fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_xlim(5, 100)
    ax.grid(True, linestyle="--", alpha=0.5)
    
    # Highlight points: $100 threshold vs $10 threshold vs $5 threshold
    for t_val in [100.0, 50.0, 20.0, 10.0]:
        p_val = (1.0 - (w_min / t_val)**gamma) * 100.0
        ax.plot(t_val, p_val, 'o', color=c_coral if t_val >= 50 else c_teal, markersize=6)
        ax.annotate(f"Threshold ${t_val:.0f}\nLockup: {p_val:.1f}%",
                    xy=(t_val, p_val),
                    xytext=(t_val - 12, p_val - 10 if t_val > 50 else p_val + 8),
                    fontsize=8.5, fontweight="bold",
                    arrowprops=dict(facecolor="#475569", arrowstyle="->", lw=1))
                    
    ax.legend(fontsize=9.5, loc="lower right")
    fig3_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_balance_lockup_probability.png")
    plt.tight_layout()
    plt.savefig(fig3_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 3 to {fig3_path}")
    print("[*] Simulation and figures completed successfully for Paper 6!")

if __name__ == "__main__":
    run_simulation()
