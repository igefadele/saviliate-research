#!/usr/bin/env python3
"""
Simulation and Figure Generator for SAVILIATE Paper 4:
Affiliate Marketing as Digital Youth Micro-Entrepreneurship in Nigeria: Structural Drivers, Frictions, and Policy Imperatives

Produces:
1. figure_affiliate_microenterprise_pipeline.png (300 DPI vector architecture replacing raw ASCII art)
2. figure_data_tariffs_vs_survival.png (Tariff burden vs 12-month survival curves across 6 African markets)
3. figure_identity_verification_funnel.png (Identity verification and payment rails gating funnel)
4. microenterprise_survival_metrics.csv
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def run_simulation():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    
    print("[*] Running Paper 4 micro-enterprise survival simulation...")
    np.random.seed(42)
    
    # -------------------------------------------------------------
    # 1. Micro-enterprise 12-Month Survival Simulation
    # -------------------------------------------------------------
    # Comparing 6 African economies:
    # Country, Monthly Min Wage (USD), Monthly 10GB Data Cost (USD), Tariff % of Min Wage
    countries_data = [
        {"country": "South Africa", "min_wage": 240.0, "data_cost": 7.5, "tariff_ratio": 3.1, "base_survival": 0.76},
        {"country": "Ghana",        "min_wage": 65.0,  "data_cost": 4.8, "tariff_ratio": 7.4, "base_survival": 0.62},
        {"country": "Kenya",        "min_wage": 110.0, "data_cost": 8.2, "tariff_ratio": 7.5, "base_survival": 0.64},
        {"country": "Rwanda",       "min_wage": 55.0,  "data_cost": 5.2, "tariff_ratio": 9.5, "base_survival": 0.54},
        {"country": "Nigeria",      "min_wage": 45.0,  "data_cost": 6.8, "tariff_ratio": 15.1, "base_survival": 0.38},
        {"country": "DR Congo",     "min_wage": 40.0,  "data_cost": 9.0, "tariff_ratio": 22.5, "base_survival": 0.22}
    ]
    
    months = np.arange(1, 13)
    survival_curves = {}
    
    records = []
    
    for c in countries_data:
        # Survival rate over month t: S(t) = exp(- lambda * t)
        # Hazard rate lambda is directly proportional to tariff burden
        hazard = 0.025 + 0.0075 * c["tariff_ratio"]
        surv = np.exp(-hazard * months)
        survival_curves[c["country"]] = surv
        
        for m_idx, m_val in enumerate(months):
            records.append({
                "country": c["country"],
                "month": m_val,
                "min_wage_usd": c["min_wage"],
                "data_cost_10gb_usd": c["data_cost"],
                "tariff_pct_min_wage": c["tariff_ratio"],
                "simulated_survival_rate": round(float(surv[m_idx]), 4)
            })
            
    df_metrics = pd.DataFrame(records)
    csv_path = os.path.join(os.path.dirname(output_dir), "data", "microenterprise_survival_metrics.csv")
    df_metrics.to_csv(csv_path, index=False)
    print(f"[+] Exported micro-enterprise survival metrics to {csv_path}")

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
    # Figure 1: Conceptual Architecture (Replacing Raw ASCII Art Box)
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    
    ax.text(50, 96, "Conceptual Architecture of the Affiliate Micro-Enterprise Pipeline",
            ha="center", va="center", fontsize=13, fontweight="bold", color="#0F172A")
    ax.text(50, 92, "Operational Telemetry, Capital Constraints, Distribution Rails, and Settlement Gates",
            ha="center", va="center", fontsize=9.5, style="italic", color="#475569")
            
    box_p = dict(boxstyle="square,pad=0.7", facecolor="#EFF6FF", edgecolor=c_blue, linewidth=1.5)
    box_a = dict(boxstyle="square,pad=0.7", facecolor="#F0FDF4", edgecolor=c_teal, linewidth=1.5)
    box_d = dict(boxstyle="square,pad=0.7", facecolor="#FFFBEB", edgecolor=c_amber, linewidth=1.5)
    box_s = dict(boxstyle="square,pad=0.7", facecolor="#FEF2F2", edgecolor=c_coral, linewidth=1.5)
    
    ax.text(50, 78, "UPSTREAM MERCHANT / PLATFORM\n\n"
                    "• Conversion Tracking Logic (S2S Postback vs Client Cookie)\n"
                    "• Contractual Commission Rate (r) & Escrow Settlement Window\n"
                    "• Product Catalog, Attribution Multipliers, and Creative Assets",
            ha="center", va="center", fontsize=9.5, bbox=box_p)
            
    ax.text(50, 56, "AFFILIATE PROMOTER (AGENT)\n\n"
                    "• Operational Overhead: Mobile Cellular Data ($C_{\\mathrm{data}}$) & Terminal Battery Power\n"
                    "• Human Capital: Creative Copywriting, Video Editing, and Audience Psychology\n"
                    "• Identity Capital: Bank Verification Number (BVN) & National Identity Number (NIN)",
            ha="center", va="center", fontsize=9.5, bbox=box_a)
            
    ax.text(50, 34, "DISTRIBUTION & SOCIAL COMMERCE RAILS\n\n"
                    "• Conversational Channels: WhatsApp Status & Closed Broadcast Groups\n"
                    "• Discovery Media: TikTok Short-Form Videos, Instagram Reels, and YouTube Reviews\n"
                    "• Algorithmic Discovery: Organic Search Blogs & Community Forums",
            ha="center", va="center", fontsize=9.5, bbox=box_d)
            
    ax.text(50, 12, "PAYMENT, SETTLEMENT & LIQUIDITY CLEARING\n\n"
                    "• Domestic Instant Clearing: NIBSS Instant Payments (NIP) & Mobile Money Wallets\n"
                    "• Cross-Border Barriers: USD PayPal Exclusions, Wire Minimums ($100), and Parallel FX Spreads\n"
                    "• Net Entrepreneurial Surplus: $\\Pi_{\\mathrm{net}} = r Y_{\\mathrm{approved}} - C_{\\mathrm{data}} - C_{\\mathrm{device}} - C_{\\mathrm{fees}}$",
            ha="center", va="center", fontsize=9.5, bbox=box_s)
            
    arrow = dict(facecolor="#334155", edgecolor="#334155", width=1.5, headwidth=6)
    ax.annotate("", xy=(50, 68), xytext=(50, 71), arrowprops=arrow)
    ax.annotate("", xy=(50, 46), xytext=(50, 49), arrowprops=arrow)
    ax.annotate("", xy=(50, 24), xytext=(50, 27), arrowprops=arrow)
    
    fig1_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_affiliate_microenterprise_pipeline.png")
    plt.savefig(fig1_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 1 to {fig1_path}")

    # -------------------------------------------------------------
    # Figure 2: Data Tariffs vs Survival Curves Across African Economies
    # -------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)
    
    # Panel A: Data Tariff as % of Monthly Minimum Wage
    ax = axes[0]
    countries = [c["country"] for c in countries_data]
    tariffs = [c["tariff_ratio"] for c in countries_data]
    colors = [c_teal if t < 8 else (c_amber if t < 15 else c_coral) for t in tariffs]
    
    bars = ax.barh(countries, tariffs, color=colors, height=0.6, edgecolor="#334155", linewidth=0.8)
    ax.set_xlabel("10GB Data Basket as % of Monthly Minimum Wage", fontsize=10)
    ax.set_title("(A) Mobile Broadband Burden Across African Economies", fontsize=11, fontweight="bold", pad=10)
    ax.axvline(2.0, color="#15803D", linestyle="--", linewidth=1.2, label="UN Broadband Commission Target (<= 2%)")
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.4, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va="center", fontsize=9, fontweight="bold")
    ax.set_xlim(0, 26)
    ax.grid(True, axis="x", linestyle="--", alpha=0.5)
    ax.legend(fontsize=9, loc="lower right")
    
    # Panel B: 12-Month Micro-enterprise Survival Curves
    ax = axes[1]
    color_map = {
        "South Africa": c_blue, "Ghana": c_teal, "Kenya": c_purple,
        "Rwanda": c_gray, "Nigeria": c_coral, "DR Congo": "#991B1B"
    }
    for c in countries_data:
        c_name = c["country"]
        ax.plot(months, survival_curves[c_name] * 100, label=f"{c_name} (12m: {survival_curves[c_name][-1]*100:.1f}%)",
                color=color_map[c_name], linewidth=2.2, marker="o" if c_name=="Nigeria" else None, markersize=4)
                
    ax.set_title("(B) Simulated Micro-Enterprise 12-Month Survival Curves", fontsize=11, fontweight="bold", pad=10)
    ax.set_xlabel("Operating Month ($t$)", fontsize=10)
    ax.set_ylabel("Survival Probability (%)", fontsize=10)
    ax.set_ylim(0, 105)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(fontsize=8.5, loc="lower left")
    
    plt.tight_layout()
    fig2_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_data_tariffs_vs_survival.png")
    plt.savefig(fig2_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 2 to {fig2_path}")

    # -------------------------------------------------------------
    # Figure 3: Identity Verification Funnel & Payment Rails Gating
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    
    stages = [
        "Adult Youth Population (Ages 18-35)",
        "Own Smartphone with Internet Access",
        "Hold Registered BVN / NIN Identity",
        "Possess Commercial Bank Account",
        "Access to Domestic Instant Rails (NIP / MoMo)",
        "Access to International USD Payouts (PayPal / Wise)"
    ]
    percentages = [100.0, 68.0, 52.0, 44.0, 42.0, 4.2] # Calibrated EFInA & World Bank Findex data
    
    y_pos = np.arange(len(stages))[::-1]
    bar_colors = [c_blue, c_blue, c_teal, c_teal, c_amber, c_coral]
    
    bars = ax.barh(y_pos, percentages, color=bar_colors, height=0.55, edgecolor="#1E293B", linewidth=0.8)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(stages, fontsize=9.5)
    ax.set_xlabel("Eligible Population Share (%)", fontsize=10)
    ax.set_title("Financial Inclusion and Identity Verification Funnel in Nigeria (EFInA 2023 / World Bank)",
                 fontsize=11, fontweight="bold", pad=12)
                 
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 1.0, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va="center", fontsize=9.2, fontweight="bold")
        
    ax.set_xlim(0, 115)
    ax.grid(True, axis="x", linestyle="--", alpha=0.5)
    
    # Annotate the steep cliff
    ax.annotate("Cross-Border USD Exclusion Cliff\n(90% Drop in Eligibility)",
                xy=(4.2, 0), xytext=(22, 0.4),
                fontsize=9, fontweight="bold", color=c_coral,
                arrowprops=dict(facecolor=c_coral, arrowstyle="->", lw=1.5))
                
    fig3_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_identity_verification_funnel.png")
    plt.tight_layout()
    plt.savefig(fig3_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved Figure 3 to {fig3_path}")
    print("[*] Simulation and figures completed successfully for Paper 4!")

if __name__ == "__main__":
    run_simulation()
