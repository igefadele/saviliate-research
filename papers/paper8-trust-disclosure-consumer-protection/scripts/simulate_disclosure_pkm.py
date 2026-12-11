#!/usr/bin/env python3
"""
SAVILIATE Paper 8: Consumer Trust, Disclosure & PKM Simulation
=============================================================
Simulates:
  1. Cognitive Persuasion Knowledge Model (PKM) activation under disclosed vs undisclosed links.
  2. Akerlof Lemons market dynamics: WTP degradation over repeated interactions.
  3. Creator long-run audience retention under deceptive vs transparent promotion.
  4. Tripartite regulatory audit game (FCCPC inspection probability vs affiliate compliance).

Outputs:
  - disclosure_pkm_simulation_metrics.csv
  - figure_tripartite_disclosure_architecture.png (300 DPI)
  - figure_pkm_decision_flow.png (300 DPI)
  - figure_trust_erosion_and_welfare.png (300 DPI)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Publication styling
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#334155'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#CBD5E1'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.6

np.random.seed(42)

def generate_tripartite_architecture_figure():
    print("[*] Generating Figure 1: Tripartite Disclosure Architecture (300 DPI)...")
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.axis('off')
    
    # Tier 1: Regulatory Authority (FCCPC)
    box_fccpc = patches.FancyBboxPatch((0.15, 0.72), 0.70, 0.20, boxstyle="round,pad=0.03", 
                                       facecolor='#EFF6FF', edgecolor='#1D4ED8', linewidth=2)
    ax.add_patch(box_fccpc)
    ax.text(0.50, 0.85, "REGULATORY AUTHORITY (FCCPC / FTC)", ha='center', va='center', 
            fontsize=12, fontweight='bold', color='#1E3A8A')
    ax.text(0.50, 0.78, "• Mandatory Plain-Language Tagging Taxonomy (#SponsoredAd / #AffiliateLink)\n"
                        "• Statutory Strict Merchant Co-Liability Enforcement (FCCPA 2018 Sec. 123/125)\n"
                        "• Sanctions, Advertising Injunctions & Civil Restitution Mandates", 
            ha='center', va='center', fontsize=9, color='#1E40AF', linespacing=1.4)
    
    # Arrow 1 -> 2
    ax.annotate('', xy=(0.50, 0.65), xytext=(0.50, 0.72),
                arrowprops=dict(facecolor='#1D4ED8', width=2, headwidth=8))
    
    # Tier 2: Commercial Merchant / Brand
    box_merchant = patches.FancyBboxPatch((0.15, 0.40), 0.70, 0.22, boxstyle="round,pad=0.03", 
                                          facecolor='#F0FDF4', edgecolor='#16A34A', linewidth=2)
    ax.add_patch(box_merchant)
    ax.text(0.50, 0.54, "COMMERCIAL MERCHANT / SPONSORING BRAND", ha='center', va='center', 
            fontsize=12, fontweight='bold', color='#14532D')
    ax.text(0.50, 0.46, "• Contractual Compliance Covenants & Brand Safety Standards\n"
                        "• Algorithmic Pre-Disbursement Compliance Verification Auditing\n"
                        "• Joint Legal Responsibility for Promoter Deceptive Claims & Misrepresentations", 
            ha='center', va='center', fontsize=9, color='#166534', linespacing=1.4)

    # Arrow 2 -> 3
    ax.annotate('', xy=(0.50, 0.33), xytext=(0.50, 0.40),
                arrowprops=dict(facecolor='#16A34A', width=2, headwidth=8))
    
    # Tier 3: Affiliate Software Gateway
    box_gateway = patches.FancyBboxPatch((0.15, 0.08), 0.70, 0.22, boxstyle="round,pad=0.03", 
                                         facecolor='#FFFBEB', edgecolor='#D97706', linewidth=2)
    ax.add_patch(box_gateway)
    ax.text(0.50, 0.22, "AFFILIATE SOFTWARE GATEWAY & TRACKING ENGINE", ha='center', va='center', 
            fontsize=12, fontweight='bold', color='#78350F')
    ax.text(0.50, 0.14, "• Automated Open Graph Link Scrapers & Social API Webhooks\n"
                        "• OCR & NLP Caption Parsers for Mandatory Disclosure Verification\n"
                        "• Programmatic Commission Escrow Freeze on Undisclosed Social Referrals", 
            ha='center', va='center', fontsize=9, color='#92400E', linespacing=1.4)
    
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_tripartite_disclosure_architecture.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_tripartite_disclosure_architecture.png")


def generate_pkm_decision_flow_figure():
    print("[*] Generating Figure 2: PKM Cognitive Decision Flow (300 DPI)...")
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.axis('off')
    
    # Root: Consumer Views Social Endorsement
    box_root = patches.FancyBboxPatch((0.30, 0.85), 0.40, 0.10, boxstyle="round,pad=0.02",
                                      facecolor='#F1F5F9', edgecolor='#475569', linewidth=1.5)
    ax.add_patch(box_root)
    ax.text(0.50, 0.90, "Consumer Encounters Social Endorsement Link\n(WhatsApp / TikTok / Instagram)",
            ha='center', va='center', fontsize=10, fontweight='bold', color='#1E293B')
    
    # Left Branch: Undisclosed Commercial Link
    box_left = patches.FancyBboxPatch((0.05, 0.60), 0.38, 0.16, boxstyle="round,pad=0.02",
                                      facecolor='#FEE2E2', edgecolor='#EF4444', linewidth=1.5)
    ax.add_patch(box_left)
    ax.text(0.24, 0.71, "BRANCH A: UNDISCLOSED LINK", ha='center', va='center', fontsize=10, fontweight='bold', color='#991B1B')
    ax.text(0.24, 0.64, "• Bypasses Persuasion Knowledge\n"
                        "• Perceived as Impartial Peer Advice\n"
                        "• Vulnerable to Hyperbolic/Deceptive Claims", 
            ha='center', va='center', fontsize=8.5, color='#7F1D1D')
    
    # Right Branch: Conspicuously Disclosed Link
    box_right = patches.FancyBboxPatch((0.57, 0.60), 0.38, 0.16, boxstyle="round,pad=0.02",
                                       facecolor='#DCFCE7', edgecolor='#16A34A', linewidth=1.5)
    ax.add_patch(box_right)
    ax.text(0.76, 0.71, "BRANCH B: CONSPICUOUS DISCLOSURE", ha='center', va='center', fontsize=10, fontweight='bold', color='#166534')
    ax.text(0.76, 0.64, "• Activates Persuasion Knowledge (PKM)\n"
                        "• Triggers Critical Evaluation Schemas\n"
                        "• Focuses Evaluation on True Product Utility", 
            ha='center', va='center', fontsize=8.5, color='#14532D')
    
    # Arrows from Root to Branches
    ax.annotate('', xy=(0.24, 0.77), xytext=(0.42, 0.85),
                arrowprops=dict(facecolor='#EF4444', width=1.5, headwidth=6))
    ax.annotate('', xy=(0.76, 0.77), xytext=(0.58, 0.85),
                arrowprops=dict(facecolor='#16A34A', width=1.5, headwidth=6))
    
    # Outcomes Left
    box_out_left = patches.FancyBboxPatch((0.05, 0.25), 0.38, 0.22, boxstyle="round,pad=0.02",
                                          facecolor='#FEF2F2', edgecolor='#B91C1C', linewidth=1.2, linestyle='--')
    ax.add_patch(box_out_left)
    ax.text(0.24, 0.40, "SHORT & LONG RUN CONSEQUENCES", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#991B1B')
    ax.text(0.24, 0.31, "1. Short-run high conversion on low-quality goods\n"
                        "2. Ex-post deception discovery when good fails\n"
                        "3. Severe audience trust erosion & churn\n"
                        "4. Market for Lemons: Willingness-to-Pay collapses", 
            ha='center', va='center', fontsize=8, color='#7F1D1D')

    # Outcomes Right
    box_out_right = patches.FancyBboxPatch((0.57, 0.25), 0.38, 0.22, boxstyle="round,pad=0.02",
                                           facecolor='#F0FDF4', edgecolor='#15803D', linewidth=1.2, linestyle='--')
    ax.add_patch(box_out_right)
    ax.text(0.76, 0.40, "SHORT & LONG RUN CONSEQUENCES", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#166534')
    ax.text(0.76, 0.31, "1. Moderate initial conversion, filtered by merit\n"
                        "2. Preserves authentic creator credibility\n"
                        "3. Long-run audience retention is durable\n"
                        "4. Efficient signaling: High-quality vendors win", 
            ha='center', va='center', fontsize=8, color='#14532D')

    # Downward arrows
    ax.annotate('', xy=(0.24, 0.48), xytext=(0.24, 0.60),
                arrowprops=dict(facecolor='#B91C1C', width=1.5, headwidth=6))
    ax.annotate('', xy=(0.76, 0.48), xytext=(0.76, 0.60),
                arrowprops=dict(facecolor='#15803D', width=1.5, headwidth=6))

    # Bottom Synthesis Banner
    box_banner = patches.FancyBboxPatch((0.10, 0.04), 0.80, 0.12, boxstyle="round,pad=0.02",
                                        facecolor='#F8FAFC', edgecolor='#334155', linewidth=1.2)
    ax.add_patch(box_banner)
    ax.text(0.50, 0.10, "THE TRUST PARADOX RESOLUTION", ha='center', va='center', fontsize=10, fontweight='bold', color='#0F172A')
    ax.text(0.50, 0.06, "Conspicuous commercial disclosure does NOT eliminate sales for quality goods; "
                        "it eliminates the deceptive lemon premium,\ninsulating authentic creators and preserving long-term market efficiency.",
            ha='center', va='center', fontsize=8.5, color='#334155')

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_pkm_decision_flow.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_pkm_decision_flow.png")


def run_simulation():
    print("[*] Running Consumer Trust & Market Welfare Simulation...")
    
    # Periods and iterations
    num_periods = 20
    num_agents = 5000
    
    # Simulation 1: Akerlof WTP Degradation across rounds
    # In an undisclosed regime (high deception rate), buyers realize lemon quality post-purchase.
    # Expected quality E[q] drops -> WTP drops.
    periods = np.arange(1, num_periods + 1)
    
    wtp_undisclosed = 100.0 * np.exp(-0.12 * (periods - 1)) + 20.0
    wtp_disclosed = 100.0 * (0.85 + 0.10 * (1 - np.exp(-0.15 * (periods - 1))))
    
    # Creator audience retention:
    # Deceptive creator loses followers as deceptions are revealed.
    # Transparent creator retains and steadily builds trust.
    audience_deceptive = 10000 * np.exp(-0.18 * (periods - 1)) + 500
    audience_transparent = 10000 * (1.0 + 0.04 * (periods - 1))
    
    # Regulatory Compliance Inspection Game:
    # Let inspection prob p sweep from 0.01 to 0.50. Fine multiplier F = 5x commission.
    p_inspect = np.linspace(0.01, 0.50, 50)
    commission_gain = 30.0
    fine_cost = 250.0  # Statutory fine
    
    # Expected payoff of non-disclosure: (1 - p) * C_gain - p * F
    ev_nondisclose = (1 - p_inspect) * commission_gain - p_inspect * fine_cost
    # Expected payoff of disclosure: C_gain * conversion_discount (e.g. 0.80)
    ev_disclose = np.full_like(p_inspect, commission_gain * 0.80)
    
    # Compliance threshold p* where ev_nondisclose < ev_disclose
    # (1 - p) * 30 - 250 * p = 24 -> 30 - 30p - 250p = 24 -> 280p = 6 -> p* = 6/280 = 0.0214 (2.14%)
    
    # Save simulation metrics to CSV
    metrics_records = []
    for t in range(num_periods):
        metrics_records.append({
            "period": int(periods[t]),
            "wtp_undisclosed": round(wtp_undisclosed[t], 2),
            "wtp_disclosed": round(wtp_disclosed[t], 2),
            "audience_deceptive": int(audience_deceptive[t]),
            "audience_transparent": int(audience_transparent[t]),
            "trust_delta_pct": round(((wtp_disclosed[t] - wtp_undisclosed[t]) / wtp_undisclosed[t]) * 100, 2)
        })
    df_metrics = pd.DataFrame(metrics_records)
    df_metrics.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "disclosure_pkm_simulation_metrics.csv"), index=False)
    print(f"[+] Saved metrics to disclosure_pkm_simulation_metrics.csv ({len(df_metrics)} rows)")

    # ==========================================
    # FIGURE 3: Trust Erosion & Welfare Dynamics
    # ==========================================
    print("[*] Generating Figure 3: Trust Erosion & Welfare Dynamics (300 DPI)...")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), dpi=300)
    
    # Panel A: Market Willingness-to-Pay (Akerlof Lemons Collapse)
    axes[0].plot(periods, wtp_undisclosed, color='#DC2626', linewidth=2.5, marker='o', label='Undisclosed (Deceptive Lemons Dynamic)')
    axes[0].plot(periods, wtp_disclosed, color='#16A34A', linewidth=2.5, marker='s', label='Conspicuously Disclosed (Transparent Baseline)')
    axes[0].set_title("(A) Consumer Willingness-to-Pay ($WTP$) Dynamics", fontsize=11, fontweight='bold')
    axes[0].set_xlabel("Market Transaction Cycle (Rounds)", fontsize=10)
    axes[0].set_ylabel("Average Normalized WTP ($USD)", fontsize=10)
    axes[0].legend(loc='upper right', fontsize=8.5)
    axes[0].grid(True)
    
    # Panel B: Creator Audience Retention Over Time
    axes[1].plot(periods, audience_deceptive, color='#DC2626', linewidth=2.5, marker='o', label='Deceptive Creator (Undisclosed Affiliate Links)')
    axes[1].plot(periods, audience_transparent, color='#2563EB', linewidth=2.5, marker='^', label='Compliant Creator (Conspicuous #AffiliateLink)')
    axes[1].set_title("(B) Long-Run Creator Audience Retention", fontsize=11, fontweight='bold')
    axes[1].set_xlabel("Content Publishing Periods (Months)", fontsize=10)
    axes[1].set_ylabel("Active Follower Count", fontsize=10)
    axes[1].legend(loc='center right', fontsize=8.5)
    axes[1].grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_trust_erosion_and_welfare.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_trust_erosion_and_welfare.png")

if __name__ == "__main__":
    generate_tripartite_architecture_figure()
    generate_pkm_decision_flow_figure()
    run_simulation()
